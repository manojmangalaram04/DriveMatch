from sqlalchemy.orm import joinedload
from app.models import Car
from app.extensions import db

MAX_PAGE_LIMIT = 50


def get_paginated_cars(filters, page=1, limit=20):
    page = max(1, page)
    limit = max(1, min(limit, MAX_PAGE_LIMIT))

    query = Car.query.options(joinedload(Car.brand)).filter(Car.is_active.is_(True))
    if filters.get("body_type"):
        query = query.filter(Car.body_type == filters["body_type"])
    if filters.get("fuel_type"):
        query = query.filter(Car.fuel_type == filters["fuel_type"])
    if filters.get("brand"):
        query = query.join(Car.brand).filter_by(name=filters["brand"])

    total = query.count()
    items = query.offset((page - 1) * limit).limit(limit).all()
    return items, total


def get_car_by_id(car_id):
    return Car.query.options(joinedload(Car.brand)).filter_by(id=car_id, is_active=True).first()
