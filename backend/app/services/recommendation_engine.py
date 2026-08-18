from sqlalchemy.orm import joinedload
from app.models import Car
from app.utils.constants import PRIORITY_MULTIPLIER
from app.services import scoring_rules as rules

# Base weights, must sum to 1.0. These get dynamically re-scaled based on
# the user's stated priorities (safety/performance/mileage/boot space).
BASE_WEIGHTS = {
    "budget": 0.20,
    "fuel_type": 0.12,
    "transmission": 0.10,
    "body_type": 0.12,
    "usage_fit": 0.08,
    "boot_space": 0.06,
    "safety": 0.10,
    "performance": 0.07,
    "mileage": 0.08,
    "brand": 0.05,
    "running_cost": 0.02,
}

PRIORITY_DRIVEN_RULES = {
    "safety": "safety_priority",
    "boot_space": "boot_space_priority",
    "performance": "performance_priority",
    "mileage": "mileage_priority",
}


def _apply_hard_filters(query, prefs):
    """Eliminates cars that cannot possibly satisfy non-negotiable constraints."""
    query = query.options(joinedload(Car.brand))
    query = query.filter(Car.is_active.is_(True))
    query = query.filter(Car.condition_type == prefs["condition_type"])
    query = query.filter(Car.seating_capacity >= prefs["family_size"])

    # Soft budget buffer of 20% on top of the range, applied as a hard cutoff
    # so we don't waste scoring cycles on wildly out-of-range cars.
    lo, hi = prefs["budget_min"], prefs["budget_max"]
    buffer = (hi - lo) * 0.2 if hi > lo else hi * 0.2
    query = query.filter(Car.price_min <= hi + buffer, Car.price_max >= lo - buffer)
    return query


def _dynamic_weights(prefs):
    """Redistributes weight: priority-driven rules get scaled by the user's
    stated priority level, and the delta is redistributed proportionally
    across the remaining rules so total weight always sums to 1.0."""
    weights = dict(BASE_WEIGHTS)
    total_before = sum(weights.values())

    for rule_key, pref_field in PRIORITY_DRIVEN_RULES.items():
        multiplier = PRIORITY_MULTIPLIER.get(prefs[pref_field], 1.0)
        weights[rule_key] = BASE_WEIGHTS[rule_key] * multiplier

    total_after = sum(weights.values())
    if total_after > 0:
        scale = total_before / total_after
        weights = {k: v * scale for k, v in weights.items()}
    return weights


def _score_car(car, prefs, weights, catalog_max_mileage, catalog_max_service_cost):
    contributions = {}

    budget_score, budget_reason = rules.score_budget(car, prefs)
    fuel_score, fuel_reason = rules.score_fuel_type(car, prefs)
    trans_score, trans_reason = rules.score_transmission(car, prefs)
    body_score, body_reason = rules.score_body_type(car, prefs)
    usage_score, usage_reason = rules.score_usage_fit(car, prefs)
    boot_score, boot_reason = rules.score_boot_space(car, prefs)
    safety_score, safety_reason = rules.score_safety(car, prefs)
    perf_score, perf_reason = rules.score_performance(car, prefs)
    mileage_score, mileage_reason = rules.score_mileage(car, prefs, catalog_max_mileage)
    brand_score, brand_reason = rules.score_brand(car, prefs)
    cost_score, cost_reason = rules.score_running_cost(car, prefs, catalog_max_service_cost)

    raw = {
        "budget": (budget_score, budget_reason),
        "fuel_type": (fuel_score, fuel_reason),
        "transmission": (trans_score, trans_reason),
        "body_type": (body_score, body_reason),
        "usage_fit": (usage_score, usage_reason),
        "boot_space": (boot_score, boot_reason),
        "safety": (safety_score, safety_reason),
        "performance": (perf_score, perf_reason),
        "mileage": (mileage_score, mileage_reason),
        "brand": (brand_score, brand_reason),
        "running_cost": (cost_score, cost_reason),
    }

    final_score = 0.0
    for key, (score, reason) in raw.items():
        weight = weights[key]
        contribution = score * weight
        final_score += contribution
        contributions[key] = {"score": score, "weight": weight, "contribution": contribution, "reason": reason}

    return final_score, contributions


def _top_reasons(contributions, limit=4):
    ranked = sorted(
        [c for c in contributions.values() if c["reason"]],
        key=lambda c: c["contribution"],
        reverse=True,
    )
    reasons = [c["reason"] for c in ranked[:limit]]
    if not reasons:
        reasons = ["Reasonable overall match based on your preferences"]
    return reasons


def get_recommendations(prefs, limit=5):
    """Main entry point. Returns (results, note) where note explains any
    relaxation applied (e.g. budget buffer widened) or None if not needed."""
    base_query = Car.query
    query = _apply_hard_filters(base_query, prefs)
    candidates = query.all()

    note = None
    if len(candidates) < limit:
        # Relax the budget buffer once (widen to 40%) before giving up
        lo, hi = prefs["budget_min"], prefs["budget_max"]
        wide_buffer = (hi - lo) * 0.4 if hi > lo else hi * 0.4
        relaxed_query = base_query.options(joinedload(Car.brand)).filter(Car.is_active.is_(True))
        relaxed_query = relaxed_query.filter(Car.condition_type == prefs["condition_type"])
        relaxed_query = relaxed_query.filter(Car.seating_capacity >= prefs["family_size"])
        relaxed_query = relaxed_query.filter(
            Car.price_min <= hi + wide_buffer, Car.price_max >= lo - wide_buffer
        )
        candidates = relaxed_query.all()
        if candidates:
            note = "Budget range was slightly widened to surface enough good matches."

    if not candidates:
        return [], "No cars matched your seating and condition requirements. Try adjusting your filters."

    catalog_max_mileage = max((c.mileage_kmpl or 0) for c in candidates) or 1
    catalog_max_service_cost = max((c.avg_service_cost_annual or 0) for c in candidates) or 1
    weights = _dynamic_weights(prefs)

    scored = []
    for car in candidates:
        final_score, contributions = _score_car(car, prefs, weights, catalog_max_mileage, catalog_max_service_cost)
        scored.append((car, final_score, contributions))

    # Sort by score desc, tie-break by resale value then mileage
    scored.sort(key=lambda x: (x[1], x[0].resale_value_score or 0, x[0].mileage_kmpl or 0), reverse=True)

    results = []
    for car, final_score, contributions in scored[:limit]:
        results.append({
            "car_id": car.id,
            "brand": car.brand.name if car.brand else None,
            "model": car.model_name,
            "variant": car.variant,
            "match_percentage": round(min(final_score, 100), 1),
            "price_display": car.price_display,
            "image_url": car.image_url,
            "reasons": _top_reasons(contributions),
            "specs_summary": {
                "fuel_type": car.fuel_type,
                "transmission": car.transmission,
                "mileage_kmpl": car.mileage_kmpl,
                "seating_capacity": car.seating_capacity,
                "boot_space_litres": car.boot_space_litres,
                "safety_rating": car.safety_rating,
            },
        })
    return results, note
