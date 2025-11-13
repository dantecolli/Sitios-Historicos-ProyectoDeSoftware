from marshmallow import fields, post_load
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from src.core.models.SitioHistorico import HistoricSite
from src.core.models.Tag import Tag
from src.core.models.SiteReview import SiteReview

from werkzeug.datastructures import ImmutableMultiDict

class HistoricSiteSchema(SQLAlchemyAutoSchema):
    ## Mapear a nombres requeridos por la consigna
    name = fields.Str(attribute="nombre")
    description = fields.Str(attribute="descripcion_completa")
    short_description = fields.Str(attribute="descripcion_breve")
    city = fields.Str(attribute="ciudad")
    province = fields.Str(attribute="provincia")
    country = fields.Str(attribute="pais")
    lat = fields.Float(attribute="latitud")
    long = fields.Float(attribute="longitud")
    
    state_of_conservation = fields.Str(attribute="estado_conservacion")
    
    inserted_at = fields.DateTime(attribute="creado", dump_only=True)
    updated_at = fields.DateTime(attribute="actualizado", dump_only=True)
    
    tags = tags = fields.Method("get_tags")
    
    def get_tags(self, obj):    
        if obj.etiquetas:
            return [tag.nombre for tag in obj.etiquetas]
        return []
    
    class Meta:
        model = HistoricSite
        load_instance = False
        include_fk = True
        exclude = (
            "content_hash", "creado", "actualizado", "deleted",
            "nombre", "descripcion_breve", "descripcion_completa", 
            "ciudad", "provincia", "categoria", "latitud", "pais",
            "longitud", "location", "estado_conservacion", "anio_inauguracion", "visible"
        )

class SiteFilterSchema(SQLAlchemyAutoSchema):
    city = fields.Str()
    province = fields.Str()
    visible = fields.Bool()
    name = fields.Str()
    description = fields.Str()
    
    tags = fields.Str()
    
    lat = fields.Float()
    long = fields.Float()
    radius = fields.Int()
    
    @post_load
    def transform_filters(self, data, **kwargs):
        field_mapping = {
            'city': 'ciudad',
            'description': 'descripcion_completa',
            'province': 'provincia', 
            'name': 'nombre',
            'visible': 'visible',
            'tags': 'etiquetas',
            'order_by': 'ordenar_por'
        }
        
        transformed = []
        for key, value in data.items():
            if key == 'tags' and value:
                # Split comma-separated string into list
                tag_names = [tag.strip() for tag in value.split(',')]
                tag_ids = Tag.map_to_id(tag_names)
                for tag_id in tag_ids:
                    transformed.append(('etiquetas', tag_id))
                    
            elif key in field_mapping:
                transformed.append((field_mapping[key], value))
            else:
                transformed.append((key, value))
        return ImmutableMultiDict(transformed)

class SiteReviewSchema(SQLAlchemyAutoSchema):
    inserted_at = fields.DateTime(attribute="creado", dump_only=True)
    updated_at = fields.DateTime(attribute="actualizado", dump_only=True)
    
    class Meta:
        model = SiteReview
        load_instance = False
        include_fk = True
        exclude = ("content_hash", "creado", "actualizado")

site_schema = HistoricSiteSchema()
sites_schema = HistoricSiteSchema(many=True)
site_filter_schema = SiteFilterSchema()
review_schema = SiteReviewSchema()
reviews_schema = SiteReviewSchema(many=True)