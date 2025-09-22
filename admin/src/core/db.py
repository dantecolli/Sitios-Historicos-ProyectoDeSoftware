from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

## Por ahi tengamos que llamarla init_app por temas de compatibilidad con frameworks. 
## Tener en cuenta por si hay un problema mas adelante
def initialize_db(app, env):
    from src.core.models.User import User
    
    db.init_app(app)
    with app.app_context():
        if env == "development":        
            ## reset_db()
            ## load_data()
            ## seed()
            pass

        elif env == "production":
            ## db.create_all()
            ## load_data()
            pass

def reset_db():
    ## IMPORTANTE: Importar todos los modelos para que se registren en SQLAlchemy
    ## Si no se hace esto, no se crean ni eliminan las tablas
    from src.core.models.Base import BaseModel
    from src.core.models.User import User
    
    db.drop_all()
    db.create_all()

## Datos de ejemplo para poblar la base
def seed():
    from src.core.models.Base import BaseModel
    
    ## Usuarios
    from src.core.models.User import User
    users = [
        {"email": "alice@example.com", "nombre": "Alice", "apellido": "Smith", "password": "1234", "rol": "user"},
        {"email": "bob@example.com", "nombre": "Bob", "apellido": "Jones", "password": "1234", "rol": "user"},
        {"email": "carol@example.com", "nombre": "Carol", "apellido": "Danvers", "password": "1234", "rol": "user"},
        {"email": "ejemplo@example.com", "nombre": "EJEMPLARDO", "apellido": "God", "password": "1234", "rol": "god"},
    ]

    for user in users:
        if User.buscar_por(email=user["email"]).__len__() == 0:
            User.crear(**user)
        else:
            print(f"{user['nombre']} ya existe")

## Datos importantes para el normal funcionamiento de la app
## Ej: roles, permisos, cuenta de admin, etc.
def load_data():
    from src.core.models.Base import BaseModel
    from src.core.models.User import User
    
    admin = User.buscar_por(rol="admin")
    if admin.__len__() == 0:
        User.crear(nombre="Admin", apellido="Admin", password="12345", email="admin@ejemplo.com", rol="admin")