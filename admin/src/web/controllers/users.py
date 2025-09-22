from src.core.models.User import User
from flask import Blueprint, render_template, request

bp = Blueprint("users", __name__, url_prefix="/usuarios")

@bp.get("/")
def index():
    return render_template("users/index.html", users=User.listar_todos())

@bp.post("/")
def create():
    data = request.form
    User.crear(**data)
    return render_template("users/index.html", users=User.listar_todos())