from src.core.db import db
from src.core.models.Base import BaseModel

class Role(BaseModel):
    __tablename__ = "roles"

    id = db.Column(db.Integer, primary_key=True)

    nombre = db.Column(db.String(100), nullable=False)
    
    def getPermissions(self, es_super_admin):
        ## Retorna la lista de permisos de un rol
        if es_super_admin:
            perms = Permission.listar_todos()
        else: 
            role_perms = RolePermission.buscar_por(rol_id = self.id)
            perms = [role_perm.permiso for role_perm in role_perms]  # Cambiado de .permission a .permiso
        return [perm.nombre for perm in perms]


    def __repr__(self):
        return f"<Role(id={self.id}, nombre={self.nombre})>"


class Permission(BaseModel):
    __tablename__ = "permissions"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)

    def __repr__(self):
        return f"<Permission(id={self.id}, nombre={self.nombre})>"

class RolePermission(BaseModel):
    __tablename__ = "role_permissions"

    id = db.Column(db.Integer, primary_key=True)
    rol_id = db.Column(db.Integer, db.ForeignKey("roles.id"), nullable=False)
    permiso_id = db.Column(db.Integer, db.ForeignKey("permissions.id"), nullable=False)

    rol = db.relationship("Role", backref=db.backref("role_permissions", lazy=True))
    permiso = db.relationship("Permission", backref=db.backref("role_permissions", lazy=True))

    def __repr__(self):
        return f"<RolePermission(id={self.id}, rol_id={self.rol_id}, permiso_id={self.permiso_id})>"