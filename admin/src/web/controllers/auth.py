from flask import Blueprint, render_template, request, redirect, url_for, session
from functools import wraps
from src.core.models.User import User

bp = Blueprint("auth", __name__)

def protect_blueprint(blueprint):
    """Aplica login_required a todas las rutas de un blueprint, excepto las de auth"""
    # No proteger las rutas de autenticación
    if blueprint.name == "auth":
        return blueprint
        
    for endpoint, view_func in blueprint.view_functions.items():
        blueprint.view_functions[endpoint] = login_required(view_func)
    return blueprint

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
        
        try:
            if User.existe(email=email):
                user = User.get(email=email)
                # Verificamos si el usuario está activo
                if not user.activo:
                    ## Redundante, pero queda por las dudas
                    return render_template("login.html", error="Usuario inactivo")
                
                # Validamos la contraseña usando hash
                if user.check_password(password):
                    session["user_id"] = user.id
                    session["email"] = email
                    session["rol_id"] = user.rol
                    session["rol_name"] = user.rol_relacion.nombre  
                    session["es_super_admin"] = user.es_super_admin
                    session["permissions"] = user.getPermissions()
                    session.permanent = True
                    print("Login exitoso")
                    return redirect(url_for("home"))
                else:
                    return render_template("login.html", error="Contraseña incorrecta")
            
            return render_template("login.html", error="Usuario no encontrado")
        except Exception as e:
            return render_template("login.html", error=str(e))

    return render_template("login.html")

@bp.route("/logout", methods=["GET", "POST"])
def logout():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))
    
    session.clear()
    print("Sesion cerrada")
    return redirect(url_for("auth.logout_success"))

@bp.route("/logout_success")
def logout_success():
    return render_template("logout_success.html")