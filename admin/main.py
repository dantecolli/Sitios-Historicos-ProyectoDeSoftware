from flask import Flask, render_template, request, redirect, url_for, session
from flask_session import Session
from werkzeug.security import generate_password_hash, check_password_hash
import psycopg2
from functools import wraps
import os, psycopg2

app = Flask(__name__, template_folder="src/web/templates")

# 🔑 Clave secreta (necesaria para firmar cookies)
app.secret_key = "clave_super_segura"

# ⚙️ Configuración de sesiones
app.config["SESSION_TYPE"] = "filesystem"   # Podría ser "sqlalchemy" si querés en BD
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"] = False  # ⚠️ ponelo en True en producción con HTTPS
app.config["PERMANENT_SESSION_LIFETIME"] = 1800  # 30 minutos
Session(app)

def get_db():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        database=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASS"]
    )

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT id, password, activo, rol FROM users WHERE email = %s", (email,))
        user = cur.fetchone()
        cur.close()
        conn.close()

        if user:
            user_id, user_password, user_activo, user_rol = user

            # Verificamos si el usuario está activo
            if not user_activo:
                return render_template("login.html", error="Usuario inactivo")

            # Validamos la contraseña usando hash
            if check_password_hash(user_password, password):
                session["user_id"] = user_id
                session["email"] = email
                session["rol"] = user_rol
                session.permanent = True
                return redirect(url_for("home"))
            else:
                return render_template("login.html", error="Contraseña incorrecta")

        return render_template("login.html", error="Usuario no encontrado")

    return render_template("login.html")

@app.route("/home")
def home():
    if "user_id" not in session:
        return redirect(url_for("login"))
    return render_template("home.html")

@app.route("/logout", methods=["GET", "POST"])
def logout():
    if "user_id" not in session:
        # Si no hay sesión activa, lo mandamos al login
        return redirect(url_for("login"))

    session.clear()
    return redirect(url_for("logout_success"))

@app.route("/logout_success")
def logout_success():
    return render_template("logout_success.html")