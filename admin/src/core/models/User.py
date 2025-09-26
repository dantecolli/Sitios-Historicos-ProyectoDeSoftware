from src.web import db
from src.core.models.Base import BaseModel
import bcrypt

class User(BaseModel):
    __tablename__ = 'users'
    __filter_blacklist__ = ["password"]
    __paginates__ = True
    
    email = db.Column(db.String, nullable=False, unique=True, index=True)
    nombre = db.Column(db.String, nullable=False)
    apellido = db.Column(db.String, nullable=False)
    password = db.Column(db.String, nullable=False)
    rol = db.Column(db.String, nullable=False)
    
    ## Para baneo, reversible
    activo = db.Column(db.Boolean, default=True)
    ## Para borrado logico, irreversible; no se evalúa email de usuarios borrados
    deleted = db.Column(db.Boolean, default=False)
    
    @classmethod
    def crear(cls, **kwargs) -> object:
        """Crea un nuevo objeto y guardarlo en la base de datos

        Params:
            kwargs: atributos del objeto a crear

        Returns:
            object: objeto creado
        """
        if 'password' in kwargs:
            kwargs['password'] = cls().hash_password(kwargs['password'])
        instance = cls(**kwargs)
        db.session.add(instance)
        db.session.commit()
        return instance

    ## Encriptado y desencriptado de contraseñas. Por ahi haya que ponerlo en un modulo aparte para el tema de sesiones
    def hash_password(self, password: str) -> str:
        """Genera un hash para la contraseña dada

        Params:
            password: contraseña en texto plano

        Returns:
            str: hash de la contraseña
        """
        salt = bcrypt.gensalt(rounds=10)
        return bcrypt.hashpw(password.encode(), salt)

    @classmethod
    def check_password(cls, password: str) -> bool:
        """Verifica si la contraseña dada coincide con el hash almacenado

        Params:
            password: contraseña en texto plano

        Returns:
            bool: True si la contraseña coincide, False en caso contrario
        """
        return bcrypt.checkpw(password.encode(), password)
    
    def __repr__(self):
        return f"<User {self.email, self.nombre, self.apellido, self.rol, self.activo}>"
