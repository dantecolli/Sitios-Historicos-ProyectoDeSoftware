# src/core/models/HistoricSite.py
from src.core.db import db
from src.core.models.Base import BaseModel

site_tags = db.Table(
    "site_tags",
    db.Column("site_id", db.Integer, db.ForeignKey("historic_sites.id"), primary_key=True),
    db.Column("tag_id", db.Integer, db.ForeignKey("tags.id"), primary_key=True),
)

class HistoricSite(BaseModel):
    __tablename__ = "historic_sites"

    nombre = db.Column(db.String(150), nullable=False, index=True)
    descripcion_breve = db.Column(db.String(300), nullable=False)
    descripcion_completa = db.Column(db.Text, nullable=False)
    ciudad = db.Column(db.String(100), nullable=False, index=True)
    provincia = db.Column(db.String(100), nullable=False, index=True)
    latitud = db.Column(db.Float, nullable=False)
    longitud = db.Column(db.Float, nullable=False)
    estado_conservacion = db.Column(db.Enum("Bueno","Regular","Malo", name="estado_conservacion"), nullable=False, index=True)
    anio_inauguracion = db.Column(db.Integer, nullable=True, index=True)
    categoria = db.Column(db.String(80), nullable=False, index=True)
    visible = db.Column(db.Boolean, default=False, index=True)

    # borrado lógico para que solo Admin pueda “eliminar”
    deleted = db.Column(db.Boolean, default=False, index=True)

    # M:N con etiquetas
    etiquetas = db.relationship("Tag", secondary=site_tags, back_populates="sitios")

class Tag(BaseModel):
    __tablename__ = "tags"
    nombre = db.Column(db.String(60), unique=True, nullable=False, index=True)
    sitios = db.relationship("HistoricSite", secondary=site_tags, back_populates="etiquetas")
