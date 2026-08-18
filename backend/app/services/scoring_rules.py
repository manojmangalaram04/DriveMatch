"""
Each rule takes (car, prefs) and returns a tuple: (score_0_to_100, reason_or_None).
Reason is only returned when the rule contributed positively/meaningfully,
so the engine can surface the top contributing reasons per car.
"""
from app.utils.constants import AUTO_FAMILY, BOOT_SPACE_THRESHOLD


def score_budget(car, prefs):
    lo, hi = prefs["budget_min"], prefs["budget_max"]
    price = car.avg_price
    if lo <= price <= hi:
        return 100, "Fits comfortably within your budget"
    # allow a soft buffer of 20% beyond the range before hitting 0
    buffer = (hi - lo) * 0.2 if hi > lo else hi * 0.2
    if price < lo:
        distance = lo - price
        limit = buffer or lo * 0.2
    else:
        distance = price - hi
        limit = buffer or hi * 0.2
    score = max(0, 100 - (distance / limit) * 100) if limit else 0
    reason = "Close to your budget range" if score >= 50 else None
    return round(score, 1), reason


def score_fuel_type(car, prefs):
    if car.fuel_type == prefs["fuel_type"]:
        return 100, f"Runs on your preferred {car.fuel_type} fuel"
    return 0, None


def score_transmission(car, prefs):
    wanted = prefs["transmission"]
    if car.transmission == wanted:
        return 100, f"{car.transmission} transmission as requested"
    if wanted in AUTO_FAMILY and car.transmission in AUTO_FAMILY:
        return 60, f"{car.transmission} gearbox in the automatic family you wanted"
    return 0, None


def score_body_type(car, prefs):
    if car.body_type in prefs["body_type"]:
        return 100, f"{car.body_type} body style matches your selection"
    return 0, None


def score_usage_fit(car, prefs):
    usage = prefs["usage_type"]
    city, hwy = car.city_suitability_score or 5, car.highway_suitability_score or 5
    if usage == "City":
        blend = city
    elif usage == "Highway":
        blend = hwy
    else:
        blend = 0.5 * city + 0.5 * hwy
    score = (blend / 10) * 100
    reason = "Well suited for your city/highway usage pattern" if score >= 70 else None
    return round(score, 1), reason


def score_boot_space(car, prefs):
    threshold = BOOT_SPACE_THRESHOLD.get(prefs["boot_space_priority"], 350)
    space = car.boot_space_litres or 0
    if space >= threshold:
        score = 100
        reason = f"Generous {space}L boot space for your needs" if prefs["boot_space_priority"] != "Low" else None
    else:
        score = max(0, (space / threshold) * 100)
        reason = None
    return round(score, 1), reason


def score_safety(car, prefs):
    rating = car.safety_rating or 3
    score = (rating / 5) * 100
    reason = None
    if prefs["safety_priority"] == "High" and rating >= 4:
        reason = f"{rating}-star safety rating matches your high safety priority"
    return round(score, 1), reason


def score_performance(car, prefs):
    perf = car.performance_score or 5
    pref = prefs["performance_priority"]
    if pref == "High":
        score = (perf / 10) * 100
        reason = "Strong performance for your driving preference" if perf >= 7 else None
    elif pref == "Low":
        # Low performance preference likely favors efficiency/comfort over raw power - stay neutral
        score = 70
        reason = None
    else:
        score = 100 - abs(perf - 6) * 8
        reason = None
    return round(max(0, score), 1), reason


def score_mileage(car, prefs, catalog_max_mileage):
    mileage = car.mileage_kmpl or 0
    if catalog_max_mileage <= 0:
        return 50, None
    score = min(100, (mileage / catalog_max_mileage) * 100)
    reason = f"Excellent {mileage} km/l mileage" if prefs["mileage_priority"] == "High" and score >= 75 else None
    return round(score, 1), reason


def score_brand(car, prefs):
    preferred = prefs["preferred_brands"]
    if not preferred:
        return 60, None  # neutral when no preference given
    if car.brand and car.brand.name in preferred:
        return 100, f"{car.brand.name} is one of your preferred brands"
    return 20, None


def score_running_cost(car, prefs, catalog_max_service_cost):
    cost = car.avg_service_cost_annual or 0
    if catalog_max_service_cost <= 0:
        return 50, None
    score = 100 - (cost / catalog_max_service_cost) * 100
    return round(max(0, score), 1), None
