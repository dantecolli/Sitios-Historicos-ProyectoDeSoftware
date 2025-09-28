from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

## Por ahi tengamos que llamarla init_app por temas de compatibilidad con frameworks. 
## Tener en cuenta por si hay un problema mas adelante
def initialize_db(app, env):
    from src.core.models.User import User
    
    db.init_app(app)
    with app.app_context():
        if env == "development":        
            reset_db()
            load_data()
            seed()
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
    from src.core.models.SitioHistorico import HistoricSite
    from src.core.models.HistorialSitio import SiteHistory
    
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
    
    from src.core.models.SitioHistorico import HistoricSite, Tag
    from src.core.models.HistorialSitio import SiteHistory
    ## Sitios Históricos
    sitios = [
        {
            "nombre": "Obelisco de Buenos Aires",
            "descripcion_breve": "Monumento histórico en la Plaza de la República.",
            "descripcion_completa": "Construido en 1936 para conmemorar el cuarto centenario de la fundación de la ciudad.",
            "ciudad": "Buenos Aires",
            "provincia": "Buenos Aires",
            "latitud": -34.6037,
            "longitud": -58.3816,
            "estado_conservacion": "Bueno",
            "anio_inauguracion": 1936,
            "categoria": "Arquitectura",
            "visible": True,
            "tags": ["monumento","arquitectura"]
        },
        {
            "nombre": "Ruinas de San Ignacio Miní",
            "descripcion_breve": "Restos de una misión jesuítica en Misiones.",
            "descripcion_completa": "Patrimonio de la Humanidad UNESCO, fundada en el siglo XVII.",
            "ciudad": "San Ignacio",
            "provincia": "Misiones",
            "latitud": -27.2550,
            "longitud": -55.5350,
            "estado_conservacion": "Regular",
            "anio_inauguracion": 1696,
            "categoria": "Sitio arqueológico",
            "visible": True,
            "tags": ["jesuitas","unesco"]
        },
        {
            "nombre": "Teatro Colón",
            "descripcion_breve": "Ópera icónica de la ciudad.",
            "descripcion_completa": "Considerado uno de los teatros líricos más importantes del mundo, inaugurado en 1908.",
            "ciudad": "Buenos Aires",
            "provincia": "Buenos Aires",
            "latitud": -34.6019,
            "longitud": -58.3831,
            "estado_conservacion": "Bueno",
            "anio_inauguracion": 1908,
            "categoria": "Infraestructura cultural",
            "visible": True,
            "tags": ["teatro","cultura"]
        },
    ]

    for s in sitios:
        existe = HistoricSite.buscar_por(nombre=s["nombre"])
        if existe:
            print(f"{s['nombre']} ya existe")
            continue
        site = HistoricSite.crear(
            nombre=s["nombre"],
            descripcion_breve=s["descripcion_breve"],
            descripcion_completa=s["descripcion_completa"],
            ciudad=s["ciudad"],
            provincia=s["provincia"],
            latitud=s["latitud"],
            longitud=s["longitud"],
            estado_conservacion=s["estado_conservacion"],
            anio_inauguracion=s["anio_inauguracion"],
            categoria=s["categoria"],
            visible=s["visible"],
        )
        # Asociar etiquetas
        etiquetas = []
        for tag_name in s["tags"]:
            tag = Tag.buscar_por(nombre=tag_name)
            if not tag:
                tag = Tag.crear(nombre=tag_name)
            etiquetas.append(tag)
        site.etiquetas = etiquetas
        db.session.commit()

## Datos importantes para el normal funcionamiento de la app
## Ej: roles, permisos, cuenta de admin, etc.
def load_data():
    from src.core.models.Base import BaseModel
    from src.core.models.User import User
    
    admin = User.buscar_por(rol="admin")
    if admin.__len__() == 0:
        User.crear(nombre="Admin", apellido="Admin", password="12345", email="admin@ejemplo.com", rol="admin")