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

    @classmethod
    def buscar_paginado(cls, args, page=1, per_page=25):
        """
        Aplica filtros y devuelve un objeto Pagination (ordenado por creado DESC).
        Siempre excluye registros borrados lógicamente.
        """
        q = cls.query.filter(cls.deleted.is_(False))

        nombre    = args.get("nombre")
        ciudad    = args.get("ciudad")
        provincia = args.get("provincia")
        categoria = args.get("categoria")
        estado    = args.get("estado")
        visible   = args.get("visible")

        if nombre:
            q = q.filter(cls.nombre.ilike(f"%{nombre.strip()}%"))
        if ciudad:
            q = q.filter_by(ciudad=ciudad.strip())
        if provincia:
            q = q.filter_by(provincia=provincia.strip())
        if categoria:
            q = q.filter_by(categoria=categoria.strip())
        if estado:
            q = q.filter_by(estado_conservacion=estado.strip())
        if visible in ("0", "1"):
            q = q.filter_by(visible=(visible == "1"))

        # Ordena y pagina (consulta ejecutada aquí)
        return q.order_by(cls.creado.desc()).paginate(
            page=page,
            per_page=per_page,
            error_out=False
        )
    
    

class Tag(BaseModel):
    __tablename__ = "tags"
    nombre = db.Column(db.String(60), unique=True, nullable=False, index=True)
    sitios = db.relationship("HistoricSite", secondary=site_tags, back_populates="etiquetas")

