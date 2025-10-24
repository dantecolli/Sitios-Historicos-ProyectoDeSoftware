from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from src.core.models.SitioHistorico import HistoricSite

class HistoricSiteSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = HistoricSite
        load_instance = False
        include_fk = True
        exclude = ("content_hash", "creado", "actualizado")

site_schema = HistoricSiteSchema()
sites_schema = HistoricSiteSchema(many=True)