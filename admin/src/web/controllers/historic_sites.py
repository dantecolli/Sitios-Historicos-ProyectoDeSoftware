# src/web/controllers/historic_sites.py
from flask import Blueprint, request, render_template, redirect, url_for, flash, abort
from src.core.models.HistorialSitio import SiteHistory
from src.core.db import db
from src.core.models.SitioHistorico import HistoricSite
from src.web.utils.sites import _validate_site_form

bp = Blueprint("sites", __name__, url_prefix="/sitios")

# ---------- Rutas ----------

@bp.route("/", methods=["GET"])
def index():
    page = max(int(request.args.get("page", 1)), 1)
    per_page = 25
    pagination = HistoricSite.buscar_paginado(request.args, page, per_page)
    return render_template("sites/index.html", pagination=pagination, items=pagination.items) # se revuelven la cantidad por pagina en el servidor 

@bp.route("/new", methods=["GET","POST"])
def create():
    if request.method == "POST":
        data = _validate_site_form(request.form)
        site = HistoricSite.crear(**data)
        flash("Sitio creado", "success")
        return redirect(url_for("sites.index"))
    return render_template("sites/form.html", mode="create")

@bp.route("/<int:site_id>/edit", methods=["GET","POST"])
def edit(site_id):
    site = HistoricSite.get(id=site_id) or abort(404)
    if request.method == "POST":
        data = _validate_site_form(request.form)
        site = site.update(**data)
        flash("Sitio actualizado", "success")
        return redirect(url_for("sites.index"))
    return render_template("sites/form.html", mode="edit", site=site)

@bp.route("/<int:site_id>/delete", methods=["POST"])
def delete(site_id):
    site = HistoricSite.get(id=site_id) or abort(404)
    site.borrado_logico()  
    flash("Sitio eliminado", "warning")
    return redirect(url_for("sites.index"))

@bp.route("/<int:site_id>/historial", methods=["GET"])
def historial(site_id):
    site = HistoricSite.get(id=site_id) or abort(404)
    historial = site.getHistorial()
    return render_template("sites/historial.html", historial=historial, sitio=site)

