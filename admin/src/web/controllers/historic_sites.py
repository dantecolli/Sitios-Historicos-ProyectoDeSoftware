# src/web/controllers/historic_sites.py
from flask import Blueprint, request, render_template, redirect, url_for, flash, abort
from src.core.models.HistorialSitio import SiteHistory
from src.core.db import db
from src.core.models.SitioHistorico import HistoricSite
from src.web.utils.sites import _validate_site_form
from src.web.controllers.auth import login_required, permission_required
from src.core.models.Tag import Tag

bp = Blueprint("sites", __name__, url_prefix="/sitios")

# ---------- Rutas ----------

@bp.route("/", methods=["GET"])
@permission_required('site_index')
def index():
    page = max(int(request.args.get("page", 1)), 1)
    per_page = 25
    pagination = HistoricSite.buscar_paginado(request.args, page, per_page)

    # Obtener todas las etiquetas ordenadas alfabéticamente
    etiquetas_lista = Tag.query.order_by(Tag.nombre).all()

    # Renderizar el template pasando también las etiquetas
    return render_template(
        "sites/index.html",
        pagination=pagination,
        items=pagination.items,
        etiquetas_lista=etiquetas_lista
    )


@bp.route("/new", methods=["GET","POST"])
@permission_required('site_create')
def create():
    if request.method == "POST":
        data = _validate_site_form(request.form)
        site = HistoricSite.crear(**data, user_id=session.get("user_id"))
                # Obtener IDs de las etiquetas seleccionadas
        tag_ids = request.form.getlist("etiquetas")
        tags = Tag.query.filter(Tag.id.in_(tag_ids)).all()

        # Crear sitio con etiquetas
        site = HistoricSite.crear(**data)
        site.etiquetas = tags
        db.session.commit()
        flash("Sitio creado", "success")
        return redirect(url_for("sites.index"))
    return render_template("sites/form.html", mode="create")

from src.core.models.Tag import Tag
@bp.route("/<int:site_id>/edit", methods=["GET","POST"])
@permission_required('site_update')
def edit(site_id):
    site = HistoricSite.get(id=site_id) or abort(404)
    if request.method == "POST":
        data = _validate_site_form(request.form)
        site = site.update(**data, user_id=session.get("user_id"), etiquetas=Tag.query.filter(Tag.id.in_(request.form.getlist("etiquetas"))).all())

        flash("Sitio actualizado", "success")
        return redirect(url_for("sites.index"))
    return render_template("sites/form.html", mode="edit", site=site)

@bp.route("/<int:site_id>/delete", methods=["POST"])
@permission_required('site_destroy')
def delete(site_id):
    site = HistoricSite.get(id=site_id) or abort(404)
    site.borrado_logico(user_id=session.get("user_id"))  
    flash("Sitio eliminado", "warning")
    return redirect(url_for("sites.index"))

@bp.route("/<int:site_id>/historial", methods=["GET"])
@permission_required('site_view_history')
def historial(site_id):
    site = HistoricSite.get(id=site_id) or abort(404)
    historial = site.getHistorial(**request.args)
    return render_template("sites/historial.html", historial=historial, sitio=site)

import csv
import io
from datetime import datetime
from flask import Response, session

@bp.route("/exportar", methods=["GET"])
@permission_required('site_export')
def export_csv():
    # --- chequeo de permisos ---
    if session.get("rol_name") != "admin" and not session.get("es_super_admin"):
        flash("No tenés permisos para exportar", "danger")
        return redirect(url_for("sites.index"))

    # --- armar query con filtros ---
    sitios = HistoricSite.buscar_filtrado(request.args).all()

    if not sitios:
        flash("No hay datos para exportar", "warning")
        return redirect(url_for("sites.index"))

    # --- generar CSV en memoria ---
    output = io.StringIO()
    writer = csv.writer(output)

    # encabezados
    writer.writerow([
        "ID", "Nombre", "Descripción breve", "Ciudad", "Provincia",
        "Estado de conservación", "Fecha de registro", "Latitud", "Longitud", "Tags"
    ])

    for sitio in sitios:
        # Evita errores si algún campo está vacío
        fecha_registro = (
            sitio.creado.strftime("%Y-%m-%d %H:%M") if getattr(sitio, "creado", None) else ""
        )

        # Si hay tags, los exporta ordenados alfabéticamente y separados por "; "
        tags = ""
        if hasattr(sitio, "etiquetas") and sitio.etiquetas:
            tags = "; ".join(sorted([t.nombre for t in sitio.etiquetas]))

        writer.writerow([
            sitio.id or "",
            sitio.nombre or "",
            sitio.descripcion_breve or "",
            sitio.ciudad or "",
            sitio.provincia or "",
            sitio.estado_conservacion or "",
            fecha_registro,
            sitio.latitud or "",
            sitio.longitud or "",
            tags
        ])

    # nombre de archivo dinámico
    filename = f"sitios_{datetime.now().strftime('%Y%m%d_%H%M')}.csv"

    # respuesta HTTP con attachment
    response = Response(output.getvalue(), mimetype="text/csv")
    response.headers["Content-Disposition"] = f"attachment; filename={filename}"
    return response
