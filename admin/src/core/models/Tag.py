import unicodedata
from src.core.db import db
from src.core.models.Base import BaseModel

def slugify_unicode(value: str) -> str:
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    return value.lower().replace(" ", "-")

site_tags = db.Table(
    "site_tags",
    db.Column("site_id", db.Integer, db.ForeignKey("historic_sites.id"), primary_key=True),
    db.Column("tag_id", db.Integer, db.ForeignKey("tags.id"), primary_key=True)
)

class Tag(BaseModel):
    __tablename__ = "tags"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), unique=True, nullable=False)
    slug = db.Column(db.String(60), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    sitios = db.relationship(
        "HistoricSite",
        secondary="site_tags",
        back_populates="etiquetas"
    )

    def __init__(self, nombre):
        if not (3 <= len(nombre) <= 50):
            raise ValueError("El nombre del tag debe tener entre 3 y 50 caracteres")
        self.nombre = nombre
        self.slug = slugify_unicode(nombre)

    def save(self):
        exists = Tag.query.filter(db.func.lower(Tag.nombre) == self.nombre.lower()).first()
        if exists and exists.id != self.id:
            raise ValueError("Ya existe un tag con ese nombre")
        db.session.add(self)
        db.session.commit()

    def delete(self):
        if self.sitios:
            raise ValueError("No se puede eliminar un tag asignado a un sitio.")
        db.session.delete(self)
        db.session.commit()
