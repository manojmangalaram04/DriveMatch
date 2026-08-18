import sys
import os
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import create_app
from app.extensions import db as _db
from app.models import Brand, Car


@pytest.fixture()
def app():
    application = create_app("testing")
    with application.app_context():
        _db.create_all()
        brand = Brand(name="TestBrand", country_origin="India")
        _db.session.add(brand)
        _db.session.flush()

        cars = [
            Car(brand_id=brand.id, model_name="EconoCar", variant="Base", price_min=6, price_max=8,
                condition_type="New", fuel_type="Petrol", transmission="Manual", body_type="Hatchback",
                seating_capacity=5, boot_space_litres=260, mileage_kmpl=22, city_suitability_score=8,
                highway_suitability_score=6, safety_rating=3, performance_score=4,
                avg_service_cost_annual=6000, resale_value_score=6),
            Car(brand_id=brand.id, model_name="SafeSUV", variant="Top", price_min=13, price_max=16,
                condition_type="New", fuel_type="Petrol", transmission="Automatic", body_type="SUV",
                seating_capacity=5, boot_space_litres=430, mileage_kmpl=17, city_suitability_score=7,
                highway_suitability_score=9, safety_rating=5, performance_score=7,
                avg_service_cost_annual=11000, resale_value_score=8),
            Car(brand_id=brand.id, model_name="TinySeater", variant="Base", price_min=6, price_max=7,
                condition_type="New", fuel_type="Petrol", transmission="Manual", body_type="Hatchback",
                seating_capacity=4, boot_space_litres=200, mileage_kmpl=20, city_suitability_score=8,
                highway_suitability_score=5, safety_rating=2, performance_score=3,
                avg_service_cost_annual=5500, resale_value_score=5),
        ]
        _db.session.add_all(cars)
        _db.session.commit()

        yield application

        _db.session.remove()
        _db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()


def base_preferences(**overrides):
    prefs = {
        "budget_min": 5,
        "budget_max": 9,
        "condition_type": "New",
        "fuel_type": "Petrol",
        "transmission": "Manual",
        "body_type": ["Hatchback"],
        "usage_type": "Mixed",
        "family_size": 4,
        "monthly_running_km": 1000,
        "annual_running_km": 12000,
        "preferred_brands": [],
        "safety_priority": "Medium",
        "boot_space_priority": "Medium",
        "performance_priority": "Medium",
        "mileage_priority": "Medium",
    }
    prefs.update(overrides)
    return prefs
