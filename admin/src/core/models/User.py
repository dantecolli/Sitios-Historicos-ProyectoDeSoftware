from src.web import db
from src.core.models.Base import BaseModel
from src.core.models.Role import Role
import bcrypt

class User(BaseModel):
    __tablename__ = 'users'
    __filter_blacklist__ = ["password"]
    __paginates__ = True
    
    email = db.Column(db.String, nullable=False, index=True)
    nombre = db.Column(db.String, nullable=False)
    apellido = db.Column(db.String, nullable=False)
    password = db.Column(db.String, nullable=False)
    rol = db.Column(db.Integer, db.ForeignKey("roles.id"), nullable=False)
    es_super_admin = db.Column(db.Boolean, default=False, nullable=False)

    rol_relacion = db.relationship("Role", backref=db.backref("users", lazy=True))
    
    ## Para baneo, reversible
    activo = db.Column(db.Boolean, default=True)
    ## Para borrado logico, irreversible; no se evalúa email de usuarios borrados
    deleted = db.Column(db.Boolean, default=False)
    
    @classmethod
    def crear(cls, **kwargs) -> object:
        if 'password' in kwargs:
            kwargs['password'] = cls().hash_password(kwargs['password'])
        if 'rol' in kwargs and kwargs['rol'] == Role.get(nombre='admin'):
            kwargs['activo'] = True
        
        if isinstance(kwargs['rol'], str):
            rol_string = kwargs.pop('rol')
            kwargs['rol'] = Role.get(nombre=rol_string).id
            
        return super().crear(**kwargs)

    def update(self, **kwargs) -> None:
        if 'rol' in kwargs and isinstance(kwargs['rol'], str):
            rol_string = kwargs.pop('rol')
            kwargs['rol'] = Role.get(nombre=rol_string).id
        
        print(kwargs)
        
        if 'password' in kwargs and kwargs['password'] != "":
            kwargs['password'] = self.hash_password(kwargs['password'])
        else:
            kwargs['password'] = self.password
        
        if 'rol' in kwargs and kwargs['rol'] == Role.get(nombre='admin'):
            kwargs['activo'] = True
            
        super().update(**kwargs)

    ## Encriptado y desencriptado de contraseñas. Por ahi haya que ponerlo en un modulo aparte para el tema de sesiones
    def hash_password(self, password: str) -> str:
        """Genera un hash para la contraseña dada

        Params:
            password: contraseña en texto plano

        Returns:
            str: hash de la contraseña
        """
        salt = bcrypt.gensalt(rounds=10)
        return bcrypt.hashpw(password.encode(), salt).decode('utf-8')    

    def check_password(self, password: str) -> bool:
        """Verifica si la contraseña dada coincide con el hash almacenado

        Params:
            password: contraseña en texto plano

        Returns:
            bool: True si la contraseña coincide, False en caso contrario
        """
        return bcrypt.checkpw(password.encode(), self.password.encode())
    
    def getPermissions(self):
        perms = self.rol_relacion.getPermissions(self.es_super_admin)
        return perms
    
    def __repr__(self):
        return f"<User {self.email, self.nombre, self.apellido, self.rol, self.activo}>"
