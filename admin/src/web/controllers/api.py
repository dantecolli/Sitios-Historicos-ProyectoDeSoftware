from flask import Blueprint, app, jsonify, request
from flask_cors import cross_origin
from src.core.models.Tag import Tag
from src.core.models.SitioHistorico import HistoricSite
from src.web.schemas.sites import site_schema, sites_schema
from src.web.schemas.tags import tag_schema, tags_schema

## define /api as the general endpoint for api routes
bp = Blueprint("api", __name__, url_prefix="/api")
@bp.route("/", methods=["GET"])
def index():
    return jsonify({"message": "API de Sitios Historicos"}), 200

@bp.route("/sites", methods=["GET"])
def sites_index():
    return sites_schema.dump(HistoricSite.listar_todos())

@bp.route("/sites/<int:site_id>", methods=["GET"])
def get_site(site_id):
    site = HistoricSite.get(id=site_id)
    if site:
        return site_schema.dump(site)
    return jsonify({"error": "No se encontro el sitio"}), 404

@bp.route("/tags", methods=["GET"])
def tag_index():
    return tags_schema.dump(Tag.listar_todos())