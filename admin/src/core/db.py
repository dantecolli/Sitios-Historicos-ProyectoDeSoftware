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
    from src.core.models.Role import Role, Permission, RolePermission
    
    db.drop_all()
    db.create_all()

## Datos de ejemplo para poblar la base
def seed():
    from src.core.models.Base import BaseModel
    
    ## Usuarios
    from src.core.models.User import User
    users = [{"email": f"user{i}@example.com", "nombre": f"User {i}", "apellido": f"Apellido {i}", "password": "1234", "rol": 3} for i in range(1, 75)]
    
    for user in users:
        if User.buscar_por(email=user["email"]).__len__() == 0:
            User.crear(**user)
        else:
            print(f"{user['nombre']} ya existe")
    
    from src.core.models.SitioHistorico import HistoricSite, Tag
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
    from src.core.models.Role import Role, Permission, RolePermission

    ## Roles
    roles = [{"name": "admin"}, {"name": "editor"}, {"name": "usuario"}]
    id_counter = 1
    for role in roles:
        if Role.buscar_por(name=role["name"]).__len__() == 0:
            Role.crear(name=role["name"], id=id_counter)
        else:
            print(f"El rol {role_name} ya existe")
        id_counter += 1

    ## Permisos
    permisos = ["user_index", "user_new", "user_update", "user_destroy", "user_show"]
    id_counter = 1
    for permiso in permisos:
        if Permission.buscar_por(name=permiso).__len__() == 0:
            Permission.crear(name=permiso, id=id_counter)
        else:
            print(f"El permiso {permiso} ya existe")
        id_counter += 1

    ## Asignar permisos a roles
    role_permissions = {
        1: permisos,  # Admin tiene todos los permisos
        2: ["user_index", "user_show"],  # Editor tiene permisos limitados
        3: []  # Usuario no tiene permisos especiales
    }
    id_counter = 1
    for role_id, perms in role_permissions.items():
    # Corregir: obtener el primer elemento de la lista
        role_list = Role.buscar_por(id=role_id)
        if role_list:  # Si la lista no está vacía
            role = role_list[0]  # Obtener el primer (y único) elemento
            
            for perm_name in perms:
                is_last = (perm_name == perms[-1])
                perm_list = Permission.buscar_por(name=perm_name)
                if perm_list:  # Si la lista no está vacía
                    perm = perm_list[0]  # Obtener el primer elemento
                    
                    existing_rp = RolePermission.buscar_por(id= id_counter, role_id=role.id, permission_id=perm.id)
                    if not existing_rp:  # Si la lista está vacía
                        RolePermission.crear(id= id_counter, role_id=role.id, permission_id=perm.id)
                else:
                    print(f"El permiso {perm_name} no existe") 
                if not is_last:
                    id_counter += 1
        else:
            print(f"El rol con id {role_id} no existe")
        id_counter += 1


    ## Cuenta de super admin

    admin = User.buscar_por(es_super_admin=True)
    if admin.__len__() == 0:
        User.crear(nombre="Admin", apellido="Admin", password="12345", email="admin@ejemplo.com", rol= 1, es_super_admin=True)