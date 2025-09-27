from src.web import db
from src.core.models.Base import BaseModel
from src.core.models.Role import Role

class User(BaseModel):
    __tablename__ = 'users'
    __filter_blacklist__ = ["password"]
    __paginates__ = True
    
    email = db.Column(db.String, nullable=False, unique=True, index=True)
    nombre = db.Column(db.String, nullable=False)
    apellido = db.Column(db.String, nullable=False)
    password = db.Column(db.String, nullable=False)
    rol = db.Column(db.Integer, db.ForeignKey("roles.id"), nullable=False)
    es_super_admin = db.Column(db.Boolean, default=False)

    rol_relacion = db.relationship("Role", backref=db.backref("users", lazy=True))
    
    activo = db.Column(db.Boolean, default=True)
    
    def __repr__(self):
        return f"<User {self.email, self.nombre, self.apellido, self.rol.name, self.activo}>"
