from app.extensions import db


class Car(db.Model):
    __tablename__ = "cars"

    id = db.Column(db.Integer, primary_key=True)
    brand_id = db.Column(db.Integer, db.ForeignKey("brands.id"), nullable=False, index=True)
    model_name = db.Column(db.String(80), nullable=False)
    variant = db.Column(db.String(80))

    price_min = db.Column(db.Float, nullable=False, index=True)
    price_max = db.Column(db.Float, nullable=False, index=True)
    condition_type = db.Column(db.String(10), nullable=False, index=True)  # New / Used

    fuel_type = db.Column(db.String(20), nullable=False, index=True)
    transmission = db.Column(db.String(20), nullable=False)

    body_type = db.Column(db.String(20), nullable=False, index=True)
    seating_capacity = db.Column(db.Integer, nullable=False, index=True)
    boot_space_litres = db.Column(db.Integer)

    mileage_kmpl = db.Column(db.Float)
    city_suitability_score = db.Column(db.Integer, default=5)
    highway_suitability_score = db.Column(db.Integer, default=5)

    safety_rating = db.Column(db.Integer, default=3)          # 0-5 (Global NCAP style)
    performance_score = db.Column(db.Integer, default=5)      # 1-10

    avg_service_cost_annual = db.Column(db.Float)
    resale_value_score = db.Column(db.Integer, default=5)     # 1-10

    image_url = db.Column(db.String(255))
    is_active = db.Column(db.Boolean, default=True)

    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())

    brand = db.relationship("Brand", back_populates="cars")

    @property
    def avg_price(self):
        return (self.price_min + self.price_max) / 2

    @property
    def price_display(self):
        def fmt(v):
            return f"₹{v:.1f}L"
        return f"{fmt(self.price_min)} - {fmt(self.price_max)}"

    def to_dict(self, detailed=False):
        data = {
            "id": self.id,
            "brand": self.brand.name if self.brand else None,
            "model": self.model_name,
            "variant": self.variant,
            "price_display": self.price_display,
            "price_min": self.price_min,
            "price_max": self.price_max,
            "condition_type": self.condition_type,
            "fuel_type": self.fuel_type,
            "transmission": self.transmission,
            "body_type": self.body_type,
            "seating_capacity": self.seating_capacity,
            "boot_space_litres": self.boot_space_litres,
            "mileage_kmpl": self.mileage_kmpl,
            "safety_rating": self.safety_rating,
            "performance_score": self.performance_score,
            "image_url": self.image_url,
        }
        if detailed:
            data.update({
                "city_suitability_score": self.city_suitability_score,
                "highway_suitability_score": self.highway_suitability_score,
                "avg_service_cost_annual": self.avg_service_cost_annual,
                "resale_value_score": self.resale_value_score,
                "brand_country_origin": self.brand.country_origin if self.brand else None,
            })
        return data
