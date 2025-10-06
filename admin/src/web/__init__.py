from flask import Flask, app, render_template
from src.web.handlers import error
from flask_session import Session
from src.core.db import initialize_db, reset_db, seed, load_data, db
from src.web.controllers.auth import protect_blueprint
from src.web.controllers import tags

session = Session()

def create_app(env="development", static_folder="../../static"):
    app = Flask(__name__, static_folder=static_folder)
    app.jinja_env.date_format = "%d-%m-%Y"
    
    ## Configuracion
    from src.web.config import config
    app.config.from_object(config[env])
    
    ## Init DB
    initialize_db(app, env)
    
    #Blueprints
    app.register_blueprint(tags.bp)

    @app.route('/')
    def home():
        from flask import session, redirect, url_for
        if "user_id" not in session:
            return redirect(url_for("auth.login"))
        return render_template("home.html")
    
    # Importar dentro de la funcion para evitar problemas de importación circular
    from src.web.controllers.auth import bp as auth_bp
    from src.web.controllers.users import bp as users_bp
    from src.web.controllers.Flags import bp as flags_bp
    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(protect_blueprint(users_bp))
    app.register_blueprint(protect_blueprint(flags_bp))

    from src.web.controllers.historic_sites import bp as sites_bp
    app.register_blueprint(protect_blueprint(sites_bp))
    
    # Register error handlers
    app.register_error_handler(404, error.not_found)
    app.register_error_handler(401, error.unauthorized)
    app.register_error_handler(500, error.internal_server_error)
    
    # Register jinja globals
    from src.web.controllers.auth import is_authenticated
    from src.web.controllers.auth import has_permission

    app.jinja_env.globals["is_authenticated"] = is_authenticated
    app.jinja_env.globals["has_permission"] = has_permission


    # Register commands
    # Al ejecutar estos comandos se inicia la app, tecnicamente. Asi que las funciones que se llaman al iniciar la app también se ejecutan.
    # Por lo tanto, si se quieren usar estos comandos, es redundante que la app resetee la DB al iniciar, por ejemplo.
    # Si quieren automatizar esta parte, ir a db.py y descomentar las llamadas a las funciones.
    
    ## Reiniciar base (drop + create)
    @app.cli.command("reset-db")
    def db_reset():
        reset_db()
        print("Base de datos reiniciada. Para cargar datos de ejemplo, ejecute 'flask seed-db'. Para cargar datos importantes para el funcionamiento de la app, ejecute 'flask load-db-data'.")
    
    ## Cargar datos de ejemplo
    @app.cli.command("seed-db")
    def db_examples():   
        seed()
        print("Datos de ejemplo cargados")
    
    ## Cargar datos importantes para el normal funcionamiento de la app
    @app.cli.command("load-db-data")
    def db_data():   
        load_data()
        print("Datos importantes cargados")
    
    return app