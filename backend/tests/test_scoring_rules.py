from app.services import scoring_rules as rules


class FakeBrand:
    def __init__(self, name):
        self.name = name


class FakeCar:
    def __init__(self, **kw):
        defaults = dict(
            fuel_type="Petrol", transmission="Manual", body_type="Hatchback",
            city_suitability_score=8, highway_suitability_score=5,
            boot_space_litres=260, safety_rating=3, performance_score=5,
            mileage_kmpl=20, avg_service_cost_annual=6000, brand=FakeBrand("Maruti Suzuki"),
            price_min=6, price_max=8,
        )
        defaults.update(kw)
        for k, v in defaults.items():
            setattr(self, k, v)
        self.avg_price = (self.price_min + self.price_max) / 2


def prefs(**kw):
    base = dict(
        budget_min=6, budget_max=8, fuel_type="Petrol", transmission="Manual",
        body_type=["Hatchback"], usage_type="Mixed", boot_space_priority="Medium",
        safety_priority="Medium", performance_priority="Medium", mileage_priority="Medium",
        preferred_brands=[],
    )
    base.update(kw)
    return base


def test_budget_score_perfect_fit():
    car = FakeCar(price_min=6, price_max=8)
    score, reason = rules.score_budget(car, prefs(budget_min=6, budget_max=8))
    assert score == 100
    assert reason is not None


def test_budget_score_far_outside_range_is_low():
    car = FakeCar(price_min=25, price_max=30)
    score, _ = rules.score_budget(car, prefs(budget_min=6, budget_max=8))
    assert score < 20


def test_fuel_type_exact_match():
    car = FakeCar(fuel_type="Diesel")
    score, reason = rules.score_fuel_type(car, prefs(fuel_type="Diesel"))
    assert score == 100
    assert reason is not None


def test_fuel_type_mismatch_scores_zero():
    car = FakeCar(fuel_type="Diesel")
    score, reason = rules.score_fuel_type(car, prefs(fuel_type="Petrol"))
    assert score == 0
    assert reason is None


def test_transmission_auto_family_gets_partial_credit():
    car = FakeCar(transmission="CVT")
    score, _ = rules.score_transmission(car, prefs(transmission="Automatic"))
    assert score == 60


def test_transmission_exact_match_full_credit():
    car = FakeCar(transmission="Manual")
    score, _ = rules.score_transmission(car, prefs(transmission="Manual"))
    assert score == 100


def test_body_type_match():
    car = FakeCar(body_type="SUV")
    score, _ = rules.score_body_type(car, prefs(body_type=["SUV", "Sedan"]))
    assert score == 100


def test_body_type_no_match():
    car = FakeCar(body_type="Hatchback")
    score, _ = rules.score_body_type(car, prefs(body_type=["SUV"]))
    assert score == 0


def test_safety_high_priority_generates_reason_for_top_rating():
    car = FakeCar(safety_rating=5)
    score, reason = rules.score_safety(car, prefs(safety_priority="High"))
    assert score == 100
    assert reason is not None


def test_safety_low_rating_no_reason_even_with_high_priority():
    car = FakeCar(safety_rating=2)
    _, reason = rules.score_safety(car, prefs(safety_priority="High"))
    assert reason is None


def test_brand_preference_boosts_preferred_brand():
    car = FakeCar(brand=FakeBrand("Tata"))
    score, reason = rules.score_brand(car, prefs(preferred_brands=["Tata", "Hyundai"]))
    assert score == 100
    assert reason is not None


def test_brand_preference_neutral_when_no_preference_given():
    car = FakeCar(brand=FakeBrand("Tata"))
    score, reason = rules.score_brand(car, prefs(preferred_brands=[]))
    assert score == 60
    assert reason is None


def test_brand_preference_penalizes_non_preferred_brand():
    car = FakeCar(brand=FakeBrand("MG"))
    score, _ = rules.score_brand(car, prefs(preferred_brands=["Tata", "Hyundai"]))
    assert score == 20
