from src.core.db import db
from src.core.models.SitioHistorico import HistoricSite
from src.web.utils import uploader
from flask import current_app

class ImagenesSitioHistorico(db.Model):
    __tablename__ = "historic_site_images"

    id = db.Column(db.Integer, primary_key=True)
    sitio_id = db.Column(db.Integer, db.ForeignKey("historic_sites.id"), nullable=False)
    image_path = db.Column(db.String(255), nullable=False)
    titulo = db.Column(db.String(255), nullable=False)
    descripcion = db.Column(db.String(300), nullable=True)
    es_portada = db.Column(db.Boolean, default=False)
    orden = db.Column(db.Integer, default=0)

    created_at = db.Column(db.DateTime, default=db.func.now())
    updated_at = db.Column(db.DateTime, default=db.func.now(), onupdate=db.func.now()) 

    sitio = db.relationship("HistoricSite", backref="imagenes")

    @classmethod
    def crear_multiples(cls, sitio_id, files, titulos, descripciones, ordenes, portada_index: int | None):
        """
        Sube múltiples imágenes a MinIO y crea los registros en BD.
        Associa archivo + título + descripción + orden + es_portada.
        NO hace commit; eso queda en la vista.
        """
        # calcular orden base (por si más adelante agregás imágenes a un sitio existente)
        max_orden = (
            db.session.query(db.func.max(cls.orden))
            .filter_by(sitio_id=sitio_id)
            .scalar()
            or 0
        )

        portada_idx = int(portada_index) if portada_index is not None else None
        primera_imagen_idx_real = None  # para setear portada por defecto si no eligieron

        for i, f in enumerate(files):
            if not (f and f.filename):
                continue  # bloque sin archivo → lo ignoramos

            titulo = (titulos[i] or "").strip() if i < len(titulos) else ""
            if not titulo:
                raise ValueError("Cada imagen debe tener un título/alt.")

            desc = (descripciones[i] or "").strip() if i < len(descripciones) else None

            # Orden: si no se especifica, usamos secuencial
            try:
                orden_val = int(ordenes[i]) if i < len(ordenes) and ordenes[i] else None
            except ValueError:
                orden_val = None

            if orden_val is None or orden_val <= 0:
                orden_val = max_orden + 1
                max_orden = orden_val

            # subir archivo
            path = uploader.upload(
                current_app.storage,
                f,
                prefix=f"sites/{sitio_id}/"
            )

            img = cls(
                sitio_id=sitio_id,
                image_path=path,
                titulo=titulo,
                descripcion=desc,
                orden=orden_val,
                es_portada=False,  # se define después
            )
            db.session.add(img)

            # nos guardamos el primer índice real para portada por defecto
            if primera_imagen_idx_real is None:
                primera_imagen_idx_real = i

        # todavía no commit, la vista se encarga
        db.session.flush()  # para que las imágenes tengan id

        # determinar portada
        if portada_idx is None:
            portada_idx = primera_imagen_idx_real

        portada_img = None
        if portada_idx is not None:
            # buscamos la imagen correspondiente a ese índice de files
            # reconstruimos el mapeo índice→instancia
            idx_real = -1
            for i, f in enumerate(files):
                if not (f and f.filename):
                    continue
                idx_real += 1
                if i == portada_idx:
                    # esta es la portada
                    portada_img = (
                        cls.query.filter_by(sitio_id=sitio_id)
                        .order_by(cls.created_at.asc(), cls.id.asc())
                        .offset(idx_real)
                        .limit(1)
                        .first()
                    )
                    break

        if portada_img:
            # marcar solo esta como portada
            cls.query.filter_by(sitio_id=sitio_id, es_portada=True).update(
                {"es_portada": False}
            )
            portada_img.es_portada = True

        return portada_img  # para que la vista pueda setear HistoricSite.imagen

    @classmethod
    def actualizar_existentes(cls, sitio_id, ids, titulos, descripciones, ordenes, borrar_ids):
        """
        Actualiza título/desc/orden de las imágenes existentes y elimina las marcadas.
        NO hace commit.
        """
        borrar_ids = {int(x) for x in borrar_ids if x}

        for i, id_str in enumerate(ids):
            try:
                img_id = int(id_str)
            except (TypeError, ValueError):
                continue

            img = cls.query.get(img_id)
            if not img or img.sitio_id != sitio_id:
                continue

            if img.id in borrar_ids:
                # acá podrías también borrar el archivo de MinIO si querés
                db.session.delete(img)
                continue

            # actualizar campos
            if i < len(titulos) and titulos[i] is not None:
                titulo = titulos[i].strip()
                if titulo:
                    img.titulo = titulo

            if i < len(descripciones):
                desc = (descripciones[i] or "").strip()
                img.descripcion = desc or None

            try:
                if i < len(ordenes) and ordenes[i]:
                    img.orden = int(ordenes[i])
            except ValueError:
                pass