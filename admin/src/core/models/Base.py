from datetime import datetime
from src.web import db

class BaseModel(db.Model):
    """Clase abstracta que proporciona operaciones CRUD para los modelos"""

    __abstract__ = True

    id = db.Column(db.Integer, primary_key=True, unique=True, autoincrement=True)
    creado = db.Column(db.DateTime, default=datetime.utcnow)
    actualizado = db.Column(db.DateTime, default=datetime.utcnow,
                            onupdate=datetime.utcnow)

    @classmethod
    def crear(cls, **kwargs) -> object:
        """Crea un nuevo objeto y guardarlo en la base de datos

        Params:
            kwargs: atributos del objeto a crear

        Returns:
            object: objeto creado
        """
        instance = cls(**kwargs)
        db.session.add(instance)
        db.session.commit()
        return instance

    @classmethod
    def update(self, **kwargs) -> None:
        """Actualiza los atributos del objeto y guarda los cambios en la base de datos

        Params:
            kwargs: atributos a actualizar
        """
        for key, value in kwargs.items():
            setattr(self, key, value)
        db.session.commit()

    @classmethod    
    def borrado_logico(self) -> None:
        """Marca el objeto como borrado sin eliminarlo de la base de datos"""
        if hasattr(self, 'deleted'):
            self.deleted = True
            db.session.commit()
        else:
            raise AttributeError("El modelo no tiene el atributo 'deleted' para borrado lógico.")

    @classmethod
    def get(cls, id: int) -> object:
        """Busca un objeto por su id

        Params:
            id: id del objeto a buscar
        Returns:
            object: objeto encontrado
        """
        query = db.session.query(cls).filter_by(id=id)
        if hasattr(cls, 'deleted'):
            query = query.filter_by(deleted=False)
        return query.first()

    @classmethod
    def listar_todos(cls) -> list:
        """Obtiene todas las filas del modelo. Ignora los borrados lógicos si el modelo tiene el campo 'deleted'

        Returns:
            list: lista de objetos
        """
        query = db.session.query(cls)
        if hasattr(cls, 'deleted'):
            query = query.filter_by(deleted=False)
        return query.all()

    @classmethod
    def buscar_por(cls, **kwargs) -> list:
        """Busca objetos que coincidan con los filtros dados. 
        Ignora los borrados lógicos si el modelo tiene el campo 'deleted'.
        Ignora los campos en la lista negra __filter_blacklist__ si está definida en la clase.

        Params:
            kwargs: filtros para la búsqueda, puede incluir 'order_by' y 'order' para ordenar resultados
        Returns:
            list: lista de objetos que coinciden con los filtros
        """
        blacklist = getattr(cls, "__filter_blacklist__", [])
        if kwargs.get("order_by") is not None:
            order_by = kwargs.pop("order_by")
            if kwargs.get("order") is not None: order = kwargs.pop("order")
            else: order = "asc"

        safe_kwargs = {k: v for k, v in kwargs.items() if k not in blacklist}
        
        query = db.session.query(cls).filter_by(**safe_kwargs).order_by(getattr(getattr(cls, order_by), order)())
        if hasattr(cls, 'deleted'):
            query = query.filter_by(deleted=False)
        return query.all()

    def __repr__(self):
        return f"<{self.__class__.__name__} id={self.id}>"