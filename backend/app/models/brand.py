from app.extensions import db


class Brand(db.Model):
    __tablename__ = "brands"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)
    country_origin = db.Column(db.String(50))
    logo_url = db.Column(db.String(255))

    cars = db.relationship("Car", back_populates="brand", lazy="dynamic")

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "country_origin": self.country_origin,
            "logo_url": self.logo_url,
        }
