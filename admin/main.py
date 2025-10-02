from src.web import create_app
from flask_session import Session

# Crear la aplicación usando la factory function
app = create_app()

# ⚙️ Configuración adicional de sesiones para main.py
app.config["SESSION_TYPE"] = "filesystem"   # Podría ser "sqlalchemy" si querés en BD
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"] = False  # ⚠️ ponelo en True en producción con HTTPS
app.config["PERMANENT_SESSION_LIFETIME"] = 1800  # 30 minutos
Session(app)

# Todas las rutas ahora están manejadas por blueprints en src/web/controllers/
# Para ejecutar la aplicación, usar: flask run