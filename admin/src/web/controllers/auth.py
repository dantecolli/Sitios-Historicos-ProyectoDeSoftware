from flask import Blueprint, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
import psycopg2
from functools import wraps
import os

bp = Blueprint("auth", __name__)

def get_db():
    """Conexión a la base de datos"""
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        database=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASS"]  # Usando la variable correcta
    )

def login_required(f):
    """Decorador para rutas que requieren autenticación"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("auth.login"))
        return f(*args, **kwargs)
    return decorated_function

@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]
        
        conn = get_db()
        cur = conn.cursor()
        
        try:
            cur.execute("SELECT id, password, activo, rol_id FROM users WHERE email = %s", (email,))
            user = cur.fetchone()
            
            if user:
                user_id, user_password, user_activo, user_rol = user
                
                # Verificamos si el usuario está activo
                if not user_activo:
                    return render_template("login.html", error="Usuario inactivo")
                
                # Validamos la contraseña usando hash
                if check_password_hash(user_password, password):
                    session["user_id"] = user_id
                    session["email"] = email
                    session["rol_id"] = user_rol
                    session.permanent = True
                    return redirect(url_for("home"))
                else:
                    return render_template("login.html", error="Contraseña incorrecta")
            
            return render_template("login.html", error="Usuario no encontrado")
            
        finally:
            cur.close()
            conn.close()

    return render_template("login.html")

@bp.route("/logout", methods=["GET", "POST"])
def logout():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))
    
    session.clear()
    return redirect(url_for("auth.logout_success"))

@bp.route("/logout_success")
def logout_success():
    return render_template("logout_success.html")