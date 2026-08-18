"""
Run with:  python -m seed.seed_runner
Idempotent: safe to run multiple times, will not create duplicate rows.
"""
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import create_app
from app.extensions import db
from app.models import Brand, Car
from seed.seed_data import BRANDS, CARS

COLUMNS = [
    "brand_name", "model_name", "variant", "price_min", "price_max", "condition_type",
    "fuel_type", "transmission", "body_type", "seating_capacity", "boot_space_litres",
    "mileage_kmpl", "city_suitability_score", "highway_suitability_score",
    "safety_rating", "performance_score", "avg_service_cost_annual", "resale_value_score",
]


def seed():
    app = create_app("development")
    with app.app_context():
        db.create_all()

        brand_map = {}
        for b in BRANDS:
            existing = Brand.query.filter_by(name=b["name"]).first()
            if not existing:
                existing = Brand(name=b["name"], country_origin=b["country_origin"])
                db.session.add(existing)
                db.session.flush()
            brand_map[b["name"]] = existing.id
        db.session.commit()

        created, skipped = 0, 0
        for row in CARS:
            data = dict(zip(COLUMNS, row))
            brand_id = brand_map[data.pop("brand_name")]

            exists = Car.query.filter_by(
                brand_id=brand_id, model_name=data["model_name"], variant=data["variant"]
            ).first()
            if exists:
                skipped += 1
                continue

            car = Car(brand_id=brand_id, **data)
            db.session.add(car)
            created += 1

        db.session.commit()
        print(f"Seed complete. Brands: {len(brand_map)} | Cars created: {created} | Cars skipped (already existed): {skipped}")


if __name__ == "__main__":
    seed()
