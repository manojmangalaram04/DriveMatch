# DriveMatch API Reference

Base URL (local development): `http://localhost:5000/api`

All responses are JSON. All error responses share this shape:

```json
{
  "error": true,
  "message": "Human-readable explanation",
  "code": "MACHINE_READABLE_CODE",
  "field": "field_name"
}
```
`field` is only present for validation errors tied to a specific input.

---

## `GET /health`

Health check for uptime monitoring / deployment platforms.

**Response `200`**
```json
{ "status": "ok" }
```

---

## `GET /meta`

Returns dropdown options for the frontend form. Brands are read live from the database, so adding a brand via the seed script or an admin tool updates the form automatically with no frontend deploy.

**Response `200`**
```json
{
  "success": true,
  "brands": ["Honda", "Hyundai", "Kia", "..."],
  "fuel_types": ["Petrol", "Diesel", "CNG", "Electric", "Hybrid"],
  "transmissions": ["Manual", "Automatic", "AMT", "CVT", "DCT"],
  "body_types": ["SUV", "Sedan", "Hatchback", "MPV", "Coupe"],
  "condition_types": ["New", "Used"],
  "priority_levels": ["Low", "Medium", "High"],
  "usage_types": ["City", "Highway", "Mixed"]
}
```

---

## `POST /recommend`

The core endpoint. Submit preferences, receive a ranked Top 5.

### Request body

| Field | Type | Required | Notes |
|---|---|---|---|
| `budget_min` | number | ✅ | In ₹ Lakhs |
| `budget_max` | number | ✅ | Must be ≥ `budget_min` |
| `condition_type` | string | ✅ | `"New"` \| `"Used"` |
| `fuel_type` | string | ✅ | One of `/meta` → `fuel_types` |
| `transmission` | string | ✅ | One of `/meta` → `transmissions` |
| `body_type` | string[] | ✅ | One or more of `/meta` → `body_types` |
| `usage_type` | string | optional (default `"Mixed"`) | `"City"` \| `"Highway"` \| `"Mixed"` |
| `family_size` | integer | ✅ | 1–9 |
| `monthly_running_km` | number | optional (default `0`) | |
| `annual_running_km` | number | optional (default `0`) | |
| `preferred_brands` | string[] | optional (default `[]`) | Soft preference, not a hard filter |
| `safety_priority` | string | optional (default `"Medium"`) | `"Low"` \| `"Medium"` \| `"High"` |
| `boot_space_priority` | string | optional (default `"Medium"`) | same scale |
| `performance_priority` | string | optional (default `"Medium"`) | same scale |
| `mileage_priority` | string | optional (default `"Medium"`) | same scale |

### Example request
```bash
curl -X POST http://localhost:5000/api/recommend \
  -H "Content-Type: application/json" \
  -d '{
    "budget_min": 9,
    "budget_max": 14,
    "condition_type": "New",
    "fuel_type": "Petrol",
    "transmission": "Automatic",
    "body_type": ["SUV"],
    "usage_type": "Mixed",
    "family_size": 5,
    "monthly_running_km": 1000,
    "annual_running_km": 12000,
    "preferred_brands": ["Hyundai", "Tata"],
    "safety_priority": "High",
    "boot_space_priority": "Medium",
    "performance_priority": "Medium",
    "mileage_priority": "High"
  }'
```

### Response `200`
```json
{
  "success": true,
  "count": 5,
  "note": null,
  "results": [
    {
      "car_id": 17,
      "brand": "Hyundai",
      "model": "Exter",
      "variant": "SX(O)",
      "match_percentage": 91.0,
      "price_display": "₹9.0L - ₹13.0L",
      "image_url": null,
      "reasons": [
        "Fits comfortably within your budget",
        "5-star safety rating matches your high safety priority",
        "Runs on your preferred Petrol fuel",
        "SUV body style matches your selection"
      ],
      "specs_summary": {
        "fuel_type": "Petrol",
        "transmission": "Automatic",
        "mileage_kmpl": 19.4,
        "seating_capacity": 5,
        "boot_space_litres": 391,
        "safety_rating": 5
      }
    }
  ]
}
```

`note` is populated (non-null) when the engine had to widen the budget buffer to surface enough matches, or is a message explaining why zero results came back.

### Error responses

| Status | `code` | Cause |
|---|---|---|
| `400` | `INVALID_JSON` | Request body isn't valid JSON |
| `400` | `VALIDATION_ERROR` | A field failed validation (see `message` / `field`) |
| `500` | `ENGINE_ERROR` | Unexpected server-side failure (logged server-side) |

---

## `GET /cars`

Paginated catalog browse — used for admin/debug views, not the core recommendation flow.

**Query params:** `page` (default `1`), `limit` (default `20`, max `50`), `body_type`, `fuel_type`, `brand`

**Response `200`**
```json
{
  "success": true,
  "total": 69,
  "page": 1,
  "limit": 20,
  "results": [ { "id": 8, "brand": "Maruti Suzuki", "model": "Brezza", "...": "..." } ]
}
```

---

## `GET /cars/<id>`

Full spec sheet for one car.

**Response `200`**
```json
{ "success": true, "result": { "id": 1, "brand": "Maruti Suzuki", "model": "Alto K10", "...": "full detailed fields" } }
```

**Response `404`**
```json
{ "error": true, "message": "Car not found", "code": "NOT_FOUND" }
```
