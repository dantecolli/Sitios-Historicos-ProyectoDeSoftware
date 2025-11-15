from flask import Blueprint, app, jsonify, request
from src.core.models.Tag import Tag
from src.core.models.SitioHistorico import HistoricSite
from src.core.models.User import User
from src.web.schemas.sites import site_schema, sites_schema, site_filter_schema, reviews_schema, review_schema
from src.web.schemas.tags import tag_schema, tags_schema

## Direccion general de la API
bp = Blueprint("api", __name__, url_prefix="/api")
@bp.route("/", methods=["GET"])
def index():
    sites = HistoricSite.get_site_by_location("-34.9234229", "-57.9542565", "52900")  # Ejemplo: buscar sitios en un radio de 5 km de Buenos Aires
    return jsonify({
        "message": "API de Sitios Históricos",
        "sample_sites_near_buenos_aires": sites_schema.dump(sites)
    }), 200

## SITIOS
@bp.route("/sites", methods=["GET"])
def sites_index():
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 25, type=int)
    args = site_filter_schema.load(request.args)
    
    sites = HistoricSite.buscar_paginado(args, page, per_page)
    
    return jsonify({
    "data": sites_schema.dump(sites.items),
    "meta": {
        "page": page,
        "per_page": per_page, 
        "total": sites.total,
        "pages": sites.pages
        }
    }), 200

@bp.route("/sites/<int:site_id>", methods=["GET"])
def get_site(site_id):
    site = HistoricSite.get(id=site_id)
    site.visit_count()
    
    if site:
        return site_schema.dump(site)
    return jsonify({"error": "No se encontro el sitio"}), 404

@bp.route("/sites", methods=["POST"])
def post_site():
    site = HistoricSite.crear(**request.json)
    return jsonify({
        "data": site_schema.dump(site)
    }), 201


## RESEÑAS
@bp.route("/sites/<int:site_id>/reviews", methods=["GET"])
def get_site_reviews(site_id):
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 25, type=int)
    
    site = HistoricSite.get(id=site_id)
    if not site:
        return jsonify({"error": "No se encontro el sitio"}), 404
    
    data = site.get_reviews(page=page, per_page=per_page)
    return jsonify({
        "data": reviews_schema.dump(data.items),
        "meta": { "page": page, "per_page": per_page, "total": data.total , "pages": data.pages }
    }), 200
    
@bp.route("/sites/<int:site_id>/reviews/<int:review_id>", methods=["GET"])
def get_site_review(site_id, review_id):
    ## La estructura de llamado es rara. Se pide el id del sitio aunque no es estrictamente necesario. Pero bueh, es lo que se pide
    site = HistoricSite.get(id=site_id)
    if not site:
        return jsonify({"error": "No se encontro el sitio"}), 404
    
    from src.core.models.SiteReview import SiteReview
    review = SiteReview.get(id=review_id)
    if not review:
        return jsonify({"error": "No se encontro la reseña"}), 404
    
    return jsonify({
        "data": review_schema.dump(review)
    }), 200

@bp.route("/sites/<int:site_id>/reviews", methods=["POST"])
def post_site_review(site_id):
    site = HistoricSite.get(id=site_id)
    if not site:
        return jsonify({"error": "No se encontro el sitio"}), 404
    
    # Extender, tal vez extraer
    rating = request.args.get("rating", None, type=int)
    comment = request.args.get("comment", None, type=str)

    if not rating or not comment:
        return jsonify({"error": "Faltan datos, el rating y el comentario son obligatorios"}), 400
    
    review = site.add_review(rating, comment)
    return jsonify({
        "data": review
    }), 201
    
@bp.route("/sites/<int:site_id>/reviews/<int:review_id>", methods=["DELETE"])
def delete_site_review(site_id, review_id):
    site = HistoricSite.get(id=site_id)
    if not site:
        return jsonify({"error": "No se encontro el sitio"}), 404
    
    from src.core.models.SiteReview import SiteReview
    review = SiteReview.get(id=review_id)
    if not review:
        return jsonify({"error": "No se encontro la reseña"}), 404
    
    review.borrado_logico()
    return jsonify({}), 200

# FAVORITOS
@bp.route("/sites/<int:site_id>/favorite", methods=["POST"])
def favorite_site(site_id):
    ## Reemplazar cuando se implemente login
    user = User.get(id=1)
    
    site = HistoricSite.get(id=site_id)
    if not site:
        return jsonify({"error": "No se encontro el sitio"}), 404
    
    return jsonify({"message": user.add_favorite(site)}), 200

@bp.route("/sites/<int:site_id>/favorite", methods=["DELETE"])
def unfavorite_site(site_id):
    ## Reemplazar cuando se implemente login
    user = User.get(id=1)
    
    site = HistoricSite.get(id=site_id)
    if not site:
        return jsonify({"error": "No se encontro el sitio"}), 404
    
    return jsonify({"message": user.remove_favorite(site)}), 200

@bp.route("me/favorites", methods=["GET"])  
def get_favorites():
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 25, type=int)
    
    ## Reemplazar cuando se implemente login
    user = User.get(id=1)
    
    data = user.get_favorites(page=page, per_page=per_page)
    return jsonify({
        "data": sites_schema.dump(data.items),
        "meta": { "page": page, "per_page": per_page, "total": data.total , "pages": data.pages }
    }), 200

# TAGS
@bp.route("/tags", methods=["GET"])
def tag_index():
    return tags_schema.dump(Tag.listar_todos())