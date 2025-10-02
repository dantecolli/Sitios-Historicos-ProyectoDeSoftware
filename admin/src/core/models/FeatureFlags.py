from src.core.db import db
from src.core.models.Base import BaseModel

class FeatureFlag(BaseModel):
    __tablename__ = "feature_flags"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.String(255), nullable=True)
    esta_activa = db.Column(db.Boolean, default=False)
    # Campo para el mensaje de mantenimiento
    mensaje_mantenimiento = db.Column(db.Text, nullable=True)

    def __repr__(self):
        return f"<FeatureFlag {self.nombre}: {self.esta_activa}>"
    
    @classmethod
    def get_maintenance_mode(cls):
        """Obtiene el estado del modo mantenimiento"""
        maintenance_flag = cls.buscar_por(nombre="admin_maintenance_mode")
        return maintenance_flag[0] if maintenance_flag else None
    
    @classmethod
    def is_maintenance_active(cls):
        """Verifica si el modo mantenimiento está activo"""
        maintenance_flag = cls.get_maintenance_mode()
        return maintenance_flag.esta_activa if maintenance_flag else False
    
    @classmethod
    def get_maintenance_message(cls):
        """Obtiene el mensaje de mantenimiento"""
        maintenance_flag = cls.get_maintenance_mode()
        return maintenance_flag.mensaje_mantenimiento if maintenance_flag else None