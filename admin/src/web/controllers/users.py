from src.core import board
from flask import Blueprint, render_template

bp = Blueprint("users", __name__, url_prefix="/usuarios")

@bp.get("/")
def index():
    users = board.list_users()
    return render_template("users/index.html", users=users)