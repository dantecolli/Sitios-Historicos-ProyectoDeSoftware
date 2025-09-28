# src/core/models/HistoricSite.py
from src.core.db import db
from src.core.models.Base import BaseModel
from sqlalchemy.ext.hybrid import hybrid_property

change_type = { "CREATE": "Creación",
               "UPDATE": "Actualización", 
               "DELETE": "Eliminado",
               "STATE_CHANGE": "Cambio de Estado",
               "TAG_CHANGE": "Cambio de Etiqueta" }

class SiteHistory (BaseModel):
    __tablename__ = "historial"
    __paginates__ = True
    
    from src.core.models.SitioHistorico import HistoricSite
    sitio_id = db.Column(db.Integer, db.ForeignKey("historic_sites.id"), nullable=False)
    sitio = db.relationship("HistoricSite", backref="historial")
    
    
    from src.core.models.User import User
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    user = db.relationship("User", backref="historial")
    
    tipo = db.Column(db.String(20), nullable=False)
    @hybrid_property
    def tipo_string(self):
        return change_type[self.tipo]
    
    fecha = db.Column(db.DateTime, nullable=False)
    
    def __repr__ (self):
        return f"Sitio: {self.sitio.nombre}, Usuario: {self.user.email}, Tipo: {self.tipo}, Fecha: {self.fecha}"