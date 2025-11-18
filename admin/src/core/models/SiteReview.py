from src.core.db import db
from src.core.models.Base import BaseModel

class SiteReview(BaseModel):
    __tablename__ = "reviews"
    __paginates__ = True
    
    from src.core.models.SitioHistorico import HistoricSite
    site_id = db.Column(db.Integer, db.ForeignKey(HistoricSite.id), nullable=False)
    
    # Usuario OAuth (opcional, para usuarios públicos)
    oauth_user_id = db.Column(db.Integer, db.ForeignKey("oauth_users.id"), nullable=True)
    
    rating = db.Column(db.Integer, nullable=False)
    comment = db.Column(db.Text, nullable=False)
    
    # Relaciones
    oauth_user = db.relationship("OAuthUser", back_populates="reviews")
    
    def __repr__ (self):
        return f"<SiteReview id={self.id}, site_id={self.site_id}, rating={self.rating}, comment={self.comment}>"