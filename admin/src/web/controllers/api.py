from flask import Blueprint, app, jsonify, request
from src.core.models.Tag import Tag
from src.core.models.SitioHistorico import HistoricSite
from src.core.models.User import User
from src.web.schemas.sites import site_schema, sites_schema, site_filter_schema, reviews_schema, review_schema, site_form_schema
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
    # ----- Paginación -----
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 25, type=int)

    # ----- Nuevo: parámetro de ordenamiento (de tu compañero) -----
    sort = request.args.get("sort", None, type=str)

    # ----- Copia de argumentos crudos para permitir filtros múltiples -----
    # (tags repetidas, etc.)
    raw_args = request.args.to_dict(flat=False)

    # ----- Quitamos parámetros que NO deben ir al schema -----
    raw_args.pop("page", None)
    raw_args.pop("per_page", None)
    raw_args.pop("sort", None)  # también lo removemos del schema

    # ----- Validamos y transformamos SOLO los filtros -----
    args = site_filter_schema.load(raw_args)

    # ----- Agregamos sort al diccionario de filtros si está presente -----
    if sort:
        args["sort"] = sort

    # ----- Búsqueda paginada -----
    sites = HistoricSite.buscar_paginado(args, page, per_page)

    # ----- Respuesta estándar -----
    return jsonify({
        "data": sites_schema.dump(sites.items),
        "meta": {
            "page": page,
            "per_page": per_page,
            "total": sites.total,
            "pages": sites.pages,
            "sort": sort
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
    ## Bloqueado porque los issues no lo piden, sería una falla de seguridad tener el endpoint abierto
    return jsonify({"message": "Este endpoint no está disponible en la versión actual de la API"}), 501
    
    ## Temporal hasta integrar login
    user_id = request.args.get("user_id", 1)
    
    ## Mapear input en ingles a lo que acepta el constructor
    mapped_args = site_form_schema.load(request.args)
    
    site = HistoricSite.crear(**mapped_args, user_id=user_id)
    return jsonify({
        "data": site_schema.dump(site)
    }), 201

@bp.route("/sites/visits", methods=["GET"])
def get_most_visited_sites():
    """Retorna los 5 sitios más visitados"""
    sites = HistoricSite.get_mas_visitados(limit=5)
    
    return jsonify({
        "data": sites_schema.dump(sites)
    }), 200

@bp.route("/sites/stars", methods=["GET"])
def get_top_rated_sites():
    """Retorna los 5 sitios mejor calificados con su puntuación media"""
    sites_with_ratings = HistoricSite.get_mejores_puntuados(limit=5)
    
    # Construir respuesta con sitio y puntuación
    data = []
    for site, rating in sites_with_ratings:
        site_data = site_schema.dump(site)
        site_data['puntuacion_media'] = round(rating, 2)
        data.append(site_data)
    
    return jsonify({
        "data": data
    }), 200

@bp.route("/sites/newest", methods=["GET"])
def get_newest_sites():
    """Retorna los 5 sitios más nuevos"""
    sites = HistoricSite.get_mas_nuevos(limit=5)
    
    return jsonify({
        "data": sites_schema.dump(sites)
    }), 200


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