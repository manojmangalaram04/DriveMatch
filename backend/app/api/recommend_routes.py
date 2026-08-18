import logging
from flask import Blueprint, request, jsonify
from app.utils.validators import validate_preferences, ValidationError
from app.services.recommendation_engine import get_recommendations

recommend_bp = Blueprint("recommend", __name__)
logger = logging.getLogger(__name__)


@recommend_bp.post("")
def recommend():
    payload = request.get_json(silent=True)
    if payload is None:
        return jsonify({"error": True, "message": "Request body must be valid JSON", "code": "INVALID_JSON"}), 400

    try:
        prefs = validate_preferences(payload)
    except ValidationError as e:
        return jsonify({"error": True, "message": e.message, "field": e.field, "code": "VALIDATION_ERROR"}), 400

    try:
        results, note = get_recommendations(prefs, limit=5)
    except Exception:
        logger.exception("Recommendation engine failed for payload: %s", prefs)
        return jsonify({
            "error": True,
            "message": "Something went wrong while generating recommendations. Please try again.",
            "code": "ENGINE_ERROR",
        }), 500

    return jsonify({
        "success": True,
        "count": len(results),
        "note": note,
        "results": results,
    })
