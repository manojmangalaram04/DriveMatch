from flask import Blueprint, request, jsonify
from app.services.car_service import get_paginated_cars, get_car_by_id

cars_bp = Blueprint("cars", __name__)


@cars_bp.get("")
def list_cars():
    page = request.args.get("page", 1, type=int)
    limit = request.args.get("limit", 20, type=int)
    filters = {
        "body_type": request.args.get("body_type"),
        "fuel_type": request.args.get("fuel_type"),
        "brand": request.args.get("brand"),
    }
    items, total = get_paginated_cars(filters, page, limit)
    return jsonify({
        "success": True,
        "total": total,
        "page": page,
        "limit": limit,
        "results": [c.to_dict() for c in items],
    })


@cars_bp.get("/<int:car_id>")
def car_detail(car_id):
    car = get_car_by_id(car_id)
    if not car:
        return jsonify({"error": True, "message": "Car not found", "code": "NOT_FOUND"}), 404
    return jsonify({"success": True, "result": car.to_dict(detailed=True)})
