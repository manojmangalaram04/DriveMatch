from app.utils.constants import (
    FUEL_TYPES, TRANSMISSIONS, BODY_TYPES, CONDITION_TYPES,
    PRIORITY_LEVELS, USAGE_TYPES,
)


class ValidationError(Exception):
    def __init__(self, message, field=None):
        super().__init__(message)
        self.message = message
        self.field = field


def validate_preferences(payload):
    """Validates the incoming /api/recommend request body.
    Raises ValidationError with a clear message on failure.
    Returns a cleaned dict on success.
    """
    if not isinstance(payload, dict):
        raise ValidationError("Request body must be a JSON object")

    def require(field, expected_type=None):
        if field not in payload or payload[field] in (None, ""):
            raise ValidationError(f"'{field}' is required", field)
        val = payload[field]
        if expected_type and not isinstance(val, expected_type):
            raise ValidationError(f"'{field}' must be of type {expected_type.__name__}", field)
        return val

    budget_min = require("budget_min", (int, float))
    budget_max = require("budget_max", (int, float))
    if budget_min <= 0 or budget_max <= 0:
        raise ValidationError("Budget values must be positive", "budget_min")
    if budget_min > budget_max:
        raise ValidationError("budget_min cannot be greater than budget_max", "budget_min")

    condition_type = require("condition_type", str)
    if condition_type not in CONDITION_TYPES:
        raise ValidationError(f"condition_type must be one of {CONDITION_TYPES}", "condition_type")

    fuel_type = require("fuel_type", str)
    if fuel_type not in FUEL_TYPES:
        raise ValidationError(f"fuel_type must be one of {FUEL_TYPES}", "fuel_type")

    transmission = require("transmission", str)
    if transmission not in TRANSMISSIONS:
        raise ValidationError(f"transmission must be one of {TRANSMISSIONS}", "transmission")

    body_type = payload.get("body_type", [])
    if isinstance(body_type, str):
        body_type = [body_type]
    if not body_type or not all(bt in BODY_TYPES for bt in body_type):
        raise ValidationError(f"body_type must contain values from {BODY_TYPES}", "body_type")

    usage_type = payload.get("usage_type", "Mixed")
    if usage_type not in USAGE_TYPES:
        raise ValidationError(f"usage_type must be one of {USAGE_TYPES}", "usage_type")

    family_size = require("family_size", int) if isinstance(payload.get("family_size"), int) else require("family_size")
    try:
        family_size = int(family_size)
    except (TypeError, ValueError):
        raise ValidationError("family_size must be a number", "family_size")
    if family_size < 1 or family_size > 9:
        raise ValidationError("family_size must be between 1 and 9", "family_size")

    monthly_running_km = payload.get("monthly_running_km", 0)
    annual_running_km = payload.get("annual_running_km", 0)
    try:
        monthly_running_km = float(monthly_running_km)
        annual_running_km = float(annual_running_km)
    except (TypeError, ValueError):
        raise ValidationError("running km fields must be numeric", "monthly_running_km")

    preferred_brands = payload.get("preferred_brands", [])
    if preferred_brands and not isinstance(preferred_brands, list):
        raise ValidationError("preferred_brands must be a list", "preferred_brands")

    for field in ["safety_priority", "boot_space_priority", "performance_priority", "mileage_priority"]:
        val = payload.get(field, "Medium")
        if val not in PRIORITY_LEVELS:
            raise ValidationError(f"{field} must be one of {PRIORITY_LEVELS}", field)

    return {
        "budget_min": float(budget_min),
        "budget_max": float(budget_max),
        "condition_type": condition_type,
        "fuel_type": fuel_type,
        "transmission": transmission,
        "body_type": body_type,
        "usage_type": usage_type,
        "family_size": family_size,
        "monthly_running_km": monthly_running_km,
        "annual_running_km": annual_running_km,
        "preferred_brands": preferred_brands or [],
        "safety_priority": payload.get("safety_priority", "Medium"),
        "boot_space_priority": payload.get("boot_space_priority", "Medium"),
        "performance_priority": payload.get("performance_priority", "Medium"),
        "mileage_priority": payload.get("mileage_priority", "Medium"),
    }
