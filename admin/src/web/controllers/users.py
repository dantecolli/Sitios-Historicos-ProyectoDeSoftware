from src.core.models.User import User
from flask import Blueprint, render_template, request, flash
from src.core.models.Role import Role
from src.web.controllers.auth import login_required

bp = Blueprint("users", __name__, url_prefix="/usuarios")

@bp.get("/")
@login_required
def index():
    list = User.listar_todos(paginate=True, order_by=request.args.get("order_by", "id"), order=request.args.get("order", "asc"))
    return render_template("users/index.html", list=list, current_sort=request.args.get("order_by", "id"), current_order=request.args.get("order", "asc"))

@bp.route("/new", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        data = request.form
        if User.existe(email=data.get("email")):
            error = "El email ya está en uso"
            return render_template("users/form.html", mode="create", error=error, user=data)
        print(data)
        User.crear(**data)
        flash("Usuario creado", "success")
        return render_template("users/index.html", list=User.listar_todos(paginate=True))
    return render_template("users/form.html", mode="create")

@bp.route("/<int:user_id>/edit", methods=["GET", "POST"])
def edit(user_id):
    user = User.get(id=user_id)
    if request.method == "POST":
        data = request.form
        user.update(**data)
        flash("Usuario editado", "success")
        return render_template("users/index.html", list=User.listar_todos(paginate=True))

    user.password = ""
    return render_template("users/form.html", mode="edit", user=user)

@bp.post("/<int:user_id>/toggle_activo")
def toggle_activo(user_id):
    user = User.get(id=user_id)
    if not user:
        return {"error": "Usuario no encontrado"}, 404
    user.update(activo=not user.activo)
    return render_template("users/index.html", list=User.listar_todos(paginate=True))

@bp.post("/<int:user_id>/delete")
def delete(user_id):
    user = User.get(id=user_id)
    if not user:
        return {"error": "Usuario no encontrado"}, 404
    user.borrado_logico()
    flash("Usuario eliminado", "warning")
    return render_template("users/index.html", list=User.listar_todos(paginate=True))