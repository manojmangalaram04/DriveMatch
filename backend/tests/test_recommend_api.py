from tests.conftest import base_preferences


def test_recommend_returns_ranked_results(client):
    resp = client.post("/api/recommend", json=base_preferences())
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["success"] is True
    assert data["count"] >= 1
    # results should be sorted descending by match_percentage
    scores = [r["match_percentage"] for r in data["results"]]
    assert scores == sorted(scores, reverse=True)


def test_recommend_excludes_cars_below_family_size(client):
    # TinySeater has seating_capacity=4; asking for family_size=5 must exclude it
    resp = client.post("/api/recommend", json=base_preferences(family_size=5, budget_min=5, budget_max=8))
    data = resp.get_json()
    models = [r["model"] for r in data["results"]]
    assert "TinySeater" not in models


def test_recommend_rejects_invalid_budget_range(client):
    resp = client.post("/api/recommend", json=base_preferences(budget_min=20, budget_max=5))
    assert resp.status_code == 400
    data = resp.get_json()
    assert data["error"] is True
    assert data["code"] == "VALIDATION_ERROR"
    assert data["field"] == "budget_min"


def test_recommend_rejects_missing_required_field(client):
    payload = base_preferences()
    del payload["fuel_type"]
    resp = client.post("/api/recommend", json=payload)
    assert resp.status_code == 400
    assert resp.get_json()["field"] == "fuel_type"


def test_recommend_rejects_non_json_body(client):
    resp = client.post("/api/recommend", data="not json", content_type="text/plain")
    assert resp.status_code == 400
    assert resp.get_json()["code"] == "INVALID_JSON"


def test_high_safety_priority_boosts_high_safety_car_score(client):
    high = client.post("/api/recommend", json=base_preferences(
        budget_min=6, budget_max=16, body_type=["Hatchback", "SUV"], safety_priority="High"
    )).get_json()
    low = client.post("/api/recommend", json=base_preferences(
        budget_min=6, budget_max=16, body_type=["Hatchback", "SUV"], safety_priority="Low"
    )).get_json()

    high_score = next(r["match_percentage"] for r in high["results"] if r["model"] == "SafeSUV")
    low_score = next(r["match_percentage"] for r in low["results"] if r["model"] == "SafeSUV")

    # Same car, same budget — only safety_priority changed. Its score must rise
    # when safety is weighted higher, proving the dynamic reweighting is live.
    assert high_score > low_score


def test_recommend_handles_zero_matches_gracefully(client):
    # No car in the fixture catalog seats 9 people
    resp = client.post("/api/recommend", json=base_preferences(family_size=9, budget_min=6, budget_max=8))
    data = resp.get_json()
    assert resp.status_code == 200
    assert data["count"] == 0
    assert data["note"] is not None


def test_meta_endpoint_returns_expected_shape(client):
    resp = client.get("/api/meta")
    data = resp.get_json()
    assert resp.status_code == 200
    assert "brands" in data and "fuel_types" in data and "body_types" in data


def test_car_detail_not_found_returns_404(client):
    resp = client.get("/api/cars/99999")
    assert resp.status_code == 404
    assert resp.get_json()["code"] == "NOT_FOUND"


def test_health_check(client):
    resp = client.get("/api/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"
