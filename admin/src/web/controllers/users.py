from src.core.models.User import User
from flask import Blueprint, render_template, request, flash
from werkzeug.security import generate_password_hash, check_password_hash

bp = Blueprint("users", __name__, url_prefix="/usuarios")

@bp.get("/")
def index():
    return render_template("users/index.html", users=User.listar_todos(paginate=True))

@bp.route("/new", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        data = request.form
        if User.existe(email=data.get("email")):
            error = "El email ya está en uso"
            return render_template("users/form.html", mode="create", error=error, user=data)
        User.crear(**data)
        flash("Usuario creado", "success")
        return render_template("users/index.html", users=User.listar_todos(paginate=True))

    return render_template("users/form.html", mode="create")

@bp.route("/<int:user_id>/edit", methods=["GET", "PUT"])
def edit(user_id):
    user = User.get(user_id)
    if not user:
        flash("Usuario no encontrado", "danger")
        return render_template("users/index.html", users=User.listar_todos(paginate=True))
    if request.method == "PUT":
        data = request.form
        if User.existe(email=data.get("email")):
            error = "El email ya está en uso"
            return render_template("users/form.html", mode="edit", error=error, user=data)
        User.editar(user_id, **data)
        flash("Usuario editado", "success")
        return render_template("users/index.html", users=User.listar_todos(paginate=True))

    return render_template("users/form.html", mode="edit", user=user)

@bp.post("/<int:user_id>/toggle_activo")
def toggle_activo(user_id):
    user = User.get(user_id)
    if not user:
        return {"error": "Usuario no encontrado"}, 404
    user.update(activo=not user.activo)
    return render_template("users/index.html", users=User.listar_todos(paginate=True))