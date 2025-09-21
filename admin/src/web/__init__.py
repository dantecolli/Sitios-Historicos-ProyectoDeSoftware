from flask import Flask, app, render_template
from src.web.handlers import error
from src.core.db import db, initialize_db

def create_app(env="development", static_folder="../../static"):
    app = Flask(__name__, static_folder=static_folder)
    
    ## Configuracion
    from src.web.config import config
    app.config.from_object(config[env])
    
    ## Init DB
    db.init_app(app)
    with app.app_context():
        initialize_db(app, env)


    @app.route('/')
    def home():
        return render_template("home.html")
    
    # Importar dentro de la funcion para evitar problemas de importación circular
    from src.web.controllers.users import bp as users_bp
    # Register blueprints
    app.register_blueprint(users_bp)
    
    # Register error handlers
    app.register_error_handler(404, error.not_found)
    app.register_error_handler(401, error.unauthorized)
    app.register_error_handler(500, error.internal_server_error)

    return app