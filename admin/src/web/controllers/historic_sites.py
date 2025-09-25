# src/web/controllers/historic_sites.py
from flask import Blueprint, request, render_template, redirect, url_for, flash, abort, make_response
from src.core.db import db
from src.core.models.SitioHistorico import HistoricSite
import csv
from io import StringIO

bp = Blueprint("sitios", __name__, url_prefix="/sitios")

# ---------- Helpers ----------

def _apply_filters(q, args):
    """Aplica los mismos filtros para index y export."""

    q = q.filter(HistoricSite.deleted.is_(False))

    nombre = args.get("nombre")
    ciudad = args.get("ciudad")
    provincia = args.get("provincia")
    categoria = args.get("categoria")
    estado = args.get("estado")
    visible = args.get("visible")

    if nombre:
        q = q.filter(HistoricSite.nombre.ilike(f"%{nombre.strip()}%"))
    if ciudad:
        q = q.filter_by(ciudad=ciudad.strip())
    if provincia:
        q = q.filter_by(provincia=provincia.strip())
    if categoria:
        q = q.filter_by(categoria=categoria.strip())
    if estado:
        q = q.filter_by(estado_conservacion=estado.strip())
    if visible in ("0", "1"):
        q = q.filter_by(visible=(visible == "1"))
    return q

def _validate_site_form(f):
    # Campos obligatorios
    required = [
        "nombre","descripcion_breve","descripcion_completa","ciudad","provincia",
        "latitud","longitud","estado_conservacion","categoria"
    ]
    missing = [k for k in required if not f.get(k)]
    if missing:
        abort(400, description=f"Faltan campos: {', '.join(missing)}")

    # Tipos
    try:
        lat = float(f["latitud"])
        lng = float(f["longitud"])
    except ValueError:
        abort(400, description="Latitud/Longitud inválidas")

    # Rangos
    if not (-90.0 <= lat <= 90.0):
        abort(400, description="Latitud fuera de rango (-90 a 90)")
    if not (-180.0 <= lng <= 180.0):
        abort(400, description="Longitud fuera de rango (-180 a 180)")

    # Enums
    if f["estado_conservacion"] not in ("Bueno", "Regular", "Malo"):
        abort(400, description="Estado de conservación inválido")

    # Año opcional
    anio_raw = (f.get("anio_inauguracion") or "").strip()
    anio = int(anio_raw) if anio_raw else None

    # Build dict
    return dict(
        nombre=f["nombre"].strip(),
        descripcion_breve=f["descripcion_breve"].strip(),
        descripcion_completa=f["descripcion_completa"].strip(),
        ciudad=f["ciudad"].strip(),
        provincia=f["provincia"].strip(),
        latitud=lat,
        longitud=lng,
        estado_conservacion=f["estado_conservacion"],
        anio_inauguracion=anio,
        categoria=f["categoria"].strip(),
    )


# ---------- Rutas ----------

@bp.route("/", methods=["GET"])
def index():
    q = _apply_filters(HistoricSite.query, request.args)
    page = max(int(request.args.get("page", 1)), 1) 
    per_page = 25 # items por página como lo pedido en la practica
    pagination = q.order_by(HistoricSite.creado.desc()).paginate(page=page, per_page=per_page, error_out=False)
    return render_template("sites/index.html", pagination=pagination, items=pagination.items) # se revuelven la cantidad por pagina en el servidor 

@bp.route("/new", methods=["GET","POST"])
def create():
    if request.method == "POST":
        data = _validate_site_form(request.form)
        site = HistoricSite.crear(**{
            **data,
            "visible": request.form.get("visible") == "on"  # checkbox
        })
        flash("Sitio creado", "success")
        return redirect(url_for("sitios.index"))
    return render_template("sites/form.html", mode="create")

@bp.route("/<int:site_id>/edit", methods=["GET","POST"])
def edit(site_id):
    site = HistoricSite.get(site_id) or abort(404)
    if request.method == "POST":
        data = _validate_site_form(request.form)
        for k, v in data.items():
            setattr(site, k, v)
        site.visible = request.form.get("visible") == "on"
        db.session.commit()
        flash("Sitio actualizado", "success")
        return redirect(url_for("sitios.index"))
    return render_template("sites/form.html", mode="edit", site=site)

@bp.route("/<int:site_id>/delete", methods=["POST"])
def delete(site_id):
    site = HistoricSite.get(site_id) or abort(404)
    site.borrado_logico()  # requiere columna `deleted` en el modelo
    flash("Sitio eliminado", "warning")
    return redirect(url_for("sitios.index"))

@bp.route("/export", methods=["GET"])
def export_csv():
    # Exporta lo mismo que estás viendo (reaplica filtros)
    q = _apply_filters(HistoricSite.query, request.args)
    rows = q.order_by(HistoricSite.creado.desc()).all()

    si = StringIO()
    writer = csv.writer(si)
    writer.writerow(["ID","Nombre","Ciudad","Provincia","Lat","Lng","Estado","Año","Categoría","Visible","Fecha registro"])
    for s in rows:
        writer.writerow([
            s.id, s.nombre, s.ciudad, s.provincia, s.latitud, s.longitud,
            s.estado_conservacion, s.anio_inauguracion, s.categoria, int(s.visible), s.fecha_registro
        ])
    output = si.getvalue()

    resp = make_response(output)
    resp.headers["Content-Type"] = "text/csv; charset=utf-8"
    resp.headers["Content-Disposition"] = "attachment; filename=sitios.csv"
    return resp
