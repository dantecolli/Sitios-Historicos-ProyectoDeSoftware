from flask import Blueprint, app, jsonify, request
from src.core.models.Tag import Tag
from src.core.models.SitioHistorico import HistoricSite
from src.web.schemas.sites import site_schema, sites_schema, site_filter_schema
from src.web.schemas.tags import tag_schema, tags_schema

## define /api as the general endpoint for api routes
bp = Blueprint("api", __name__, url_prefix="/api")
@bp.route("/", methods=["GET"])
def index():
    return jsonify({"message": "API de Sitios Historicos"}), 200

@bp.route("/sites", methods=["GET"])
def sites_index():
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 25, type=int)
    args = site_filter_schema.load(request.args)
    
    sites = HistoricSite.buscar_paginado(args, page, per_page)
    
    return jsonify({
        "data": sites_schema.dump(sites.items),
        "meta" : {
            "page": page,
            "per_page": per_page,
            "total": sites.total,
            "pages" : sites.pages
        }
    }, 200)
    
    return sites_schema.dump(HistoricSite.listar_todos())

@bp.route("/sites/<int:site_id>", methods=["GET"])
def get_site(site_id):
    site = HistoricSite.get(id=site_id)
    if site:
        return site_schema.dump(site)
    return jsonify({"error": "No se encontro el sitio"}), 404

@bp.route("/sites", methods=["POST"])
def post_site():
    site = HistoricSite.crear(**request.json)
    return jsonify({
        "data": site_schema.dump(site)
    }), 201

@bp.route("/tags", methods=["GET"])
def tag_index():
    return tags_schema.dump(Tag.listar_todos())