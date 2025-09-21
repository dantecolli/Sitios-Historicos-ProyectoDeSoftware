from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def initialize_db(app, env):
    from src.core.models.User import User
    
    if env == "development":        
        ## Resetear tablas
        db.drop_all()
        db.create_all()
        
        ## Crear datos de ejemplo
        User.crear(nombre="Alice", apellido="Smith", password="1234", email="alice@example.com", rol="user")
        User.crear(nombre="Bob", apellido="Jones", password="1234", email="bob@example.com", rol="user")
        User.crear(nombre="Carol", apellido="Danvers", password="1234", email="carol@example.com", rol="user")
        User.crear(nombre="EJEMPLARDO", apellido="God", password="1234", email="ejemplo@example.com", rol="god")

    elif env == "production":
        db.create_all()
    
    ## Hardcodear usuario admin si no existe
    admin = User.buscar_por(rol="admin")
    if admin.__len__() == 0:
        User.crear(nombre="Admin", apellido="Admin", password="12345", email="admin@ejemplo.com", rol="admin")
    
    print(User.buscar_por(password="12345"))
