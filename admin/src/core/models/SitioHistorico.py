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
    
    ## Temporal hasta integrar el login, se usa para hardcodear ejemplos
    user_id = 1

    # borrado lógico para que solo Admin pueda “eliminar”
    deleted = db.Column(db.Boolean, default=False, index=True)

    # M:N con etiquetas
    etiquetas = db.relationship("Tag", secondary=site_tags, back_populates="sitios")
    
    @classmethod
    def crear(cls, **kwargs) -> object:
        from src.core.models.HistorialSitio import SiteHistory
        
        instance = super().crear(**kwargs)
        
        if "user_id" in kwargs:
            instance.user_id = kwargs.pop("user_id")
        
        SiteHistory.crear(sitio=instance, user_id=instance.user_id, tipo="CREATE", fecha=instance.creado)
        return instance
    
    def update(self, **kwargs) -> object:
        from src.core.models.HistorialSitio import SiteHistory
        if "user_id" in kwargs:
            self.user_id = kwargs.pop("user_id")
        
        changes = { key: value for key, value in kwargs.items() if getattr(self, key) != value }
        instance = super().update(**kwargs)
        
        keys = ["nombre", "descripcion_breve", "descripcion_completa", "ciudad", "provincia", "latitud", "longitud", "estado_conservacion", "anio_inauguracion", "categoria"]
        
        if "visible" in changes:
            SiteHistory.crear(sitio=self, user_id=self.user_id, tipo="STATE_CHANGE", fecha=self.actualizado)
        if  any(key in changes for key in keys):
            SiteHistory.crear(sitio=self, user_id=self.user_id, tipo="UPDATE", fecha=self.actualizado)
        
        ## No va a entrar porque no esta implementado
        if "etiquetas" in changes:
            SiteHistory.crear(sitio=self, user_id=self.user_id, tipo="TAG_CHANGE", fecha=self.actualizado)
        
        return instance
    
    def borrado_logico(self, **kwargs) -> object:
        from src.core.models.HistorialSitio import SiteHistory
        if "user_id" in kwargs:
            self.user_id = kwargs.pop("user_id")
        
        super().borrado_logico()
        
        SiteHistory.crear(sitio=self, user_id=self.user_id, tipo="DELETE", fecha=self.actualizado)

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
    
    @classmethod
    def buscar_filtrado(cls, args):
        q = cls.query.filter(cls.deleted.is_(False))

        if args.get("nombre"):
            q = q.filter(cls.nombre.ilike(f"%{args['nombre'].strip()}%"))
        if args.get("ciudad"):
            q = q.filter_by(ciudad=args["ciudad"].strip())
        if args.get("provincia"):
            q = q.filter_by(provincia=args["provincia"].strip())
        if args.get("categoria"):
            q = q.filter_by(categoria=args["categoria"].strip())
        if args.get("estado"):
            q = q.filter_by(estado_conservacion=args["estado"].strip())
        if args.get("visible") in ("0", "1"):
            q = q.filter_by(visible=(args["visible"] == "1"))
        return q.order_by(cls.creado.desc())
    
    def getHistorial(self):
        from src.core.models.HistorialSitio import SiteHistory
        hist = SiteHistory.buscar_por(sitio_id=self.id, order_by="fecha", order="desc")
        return hist
    

class Tag(BaseModel):
    __tablename__ = "tags"
    nombre = db.Column(db.String(60), unique=True, nullable=False, index=True)
    sitios = db.relationship("HistoricSite", secondary=site_tags, back_populates="etiquetas")

