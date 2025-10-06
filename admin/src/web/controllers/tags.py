from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from src.core.models.Tag import Tag, slugify_unicode
from src.core.db import db
from src.web.controllers.auth import login_required, permission_required
from functools import wraps

bp = Blueprint("tags", __name__, url_prefix="/tags")

# --- Decorador: solo admin o editor ---
def editor_or_admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        rol_name = session.get("rol_name")  # guardado en login
        if rol_name not in ("admin", "editor"):
            flash("No tenés permisos para gestionar tags.", "danger")
            return redirect(url_for("home"))
        return f(*args, **kwargs)
    return decorated_function

# --- Listar tags ---
@bp.route("/")
@permission_required('tag_index')
def index():
    q = request.args.get("q", "")
    order = request.args.get("order", "nombre")
    page = request.args.get("page", 1, type=int)

    query = Tag.query
    if q:
        query = query.filter(Tag.nombre.ilike(f"%{q}%"))

    if order == "nombre":
        query = query.order_by(Tag.nombre.asc())
    elif order == "created_at":
        query = query.order_by(Tag.created_at.desc())

    tags = query.paginate(page=page, per_page=25)

    return render_template("tags/index.html", tags=tags, q=q, order=order)

# --- Crear tag ---
@bp.route("/create", methods=["GET", "POST"])
@login_required
@permission_required('tag_new')
def create():
    if request.method == "POST":
        nombre = request.form.get("nombre")
        try:
            tag = Tag(nombre=nombre)
            tag.save()
            flash("Tag creado con éxito", "success")
            return redirect(url_for("tags.index"))
        except Exception as e:
            flash(str(e), "danger")
    return render_template("tags/form.html")

# --- Editar tag ---
@bp.route("/<int:id>/edit", methods=["GET", "POST"])
@login_required
@permission_required('tag_update')
def edit(id):
    tag = Tag.query.get_or_404(id)
    if request.method == "POST":
        nuevo_nombre = request.form.get("nombre")
        try:
            tag.nombre = nuevo_nombre
            tag.slug = slugify_unicode(nuevo_nombre)
            tag.save()
            flash("Tag editado correctamente", "success")
            return redirect(url_for("tags.index"))
        except Exception as e:
            flash(str(e), "danger")
    return render_template("tags/form.html", tag=tag)

# --- Eliminar tag ---
@bp.route("/<int:id>/delete", methods=["POST"])
@permission_required('tag_destroy')
def delete(id):
    tag = Tag.query.get_or_404(id)
    try:
        tag.delete()
        flash("Tag eliminado", "success")
    except Exception as e:
        flash(str(e), "danger")
    return redirect(url_for("tags.index"))
