from src.core.db import db
from src.core.models.Base import BaseModel

class FeatureFlag(BaseModel):
    __tablename__ = "feature_flags"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    esta_activa = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f"<FeatureFlag {self.nombre}: {self.esta_activa}>"