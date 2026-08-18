from flask import Blueprint, jsonify
from app.models import Brand
from app.utils.constants import FUEL_TYPES, TRANSMISSIONS, BODY_TYPES, CONDITION_TYPES, PRIORITY_LEVELS, USAGE_TYPES

meta_bp = Blueprint("meta", __name__)


@meta_bp.get("")
def get_meta():
    brands = [b.name for b in Brand.query.order_by(Brand.name).all()]
    return jsonify({
        "success": True,
        "brands": brands,
        "fuel_types": FUEL_TYPES,
        "transmissions": TRANSMISSIONS,
        "body_types": BODY_TYPES,
        "condition_types": CONDITION_TYPES,
        "priority_levels": PRIORITY_LEVELS,
        "usage_types": USAGE_TYPES,
    })
