# DriveMatch — Personalized Car Recommendation Platform

A full-stack web application that recommends the Top 5 cars for a user out of a curated Indian-market catalog, using a transparent, weighted, rule-based recommendation engine — not a black box. Every recommendation comes with a match percentage and plain-English reasons.

Built as a portfolio-grade project demonstrating production engineering practices: clean layered architecture, indexed queries with eager loading, centralized validation and error handling, and a documented, testable recommendation algorithm.

---

## Table of contents

- [Features](#features)
- [Tech stack](#tech-stack)
- [Architecture](#architecture)
- [Folder structure](#folder-structure)
- [Installation](#installation)
- [Running the app](#running-the-app)
- [API documentation](#api-documentation)
- [Recommendation algorithm](#recommendation-algorithm)
- [Screenshots](#screenshots)
- [Testing](#testing)
- [Future improvements](#future-improvements)
- [Engineering review](#engineering-review)

---

## Features

- **14-input preference form** — budget, condition, fuel, transmission, body type, usage pattern, family size, running distance, preferred brands, and four priority sliders (safety, boot space, performance, mileage)
- **Top 5 ranked recommendations** with a 0–100% match score
- **Transparent reasoning** — each result lists the specific factors that drove its ranking
- **Dynamic personalization** — priority fields don't just score a car, they reweight the entire algorithm, so two users with the same budget get visibly different results
- **Full car detail pages** with complete spec sheets
- **69-car seed catalog** across 12 real Indian-market brands, spanning ₹4.5L–₹51L
- Responsive UI across desktop, tablet, and mobile

---

## Tech stack

| Layer | Technology |
|---|---|
| Frontend | React 18, Vite, Tailwind CSS, Axios, React Router v6 |
| Backend | Flask 3 (application factory + blueprints), SQLAlchemy |
| Database | SQLite (dev) — swappable to PostgreSQL via one env var |
| Tooling | Git, npm, pip |

---

## Architecture

```
┌────────────────────────┐
│  React SPA (Vite)      │  Preference form → Axios → Results & detail pages
└───────────┬─────────────┘
            │ HTTPS / JSON
┌───────────▼─────────────┐
│  Flask API               │
│  routes → services →     │  Thin routes, business logic in services,
│  recommendation engine   │  recommendation engine isolated & unit-testable
└───────────┬─────────────┘
            │ SQLAlchemy ORM (eager-loaded, indexed)
┌───────────▼─────────────┐
│  SQLite (drivematch.db)  │  brands, cars — indexed on filter columns
└──────────────────────────┘
```

Full request flow: the form posts 14 preference fields → the backend validates them → hard filters (seating capacity, condition, budget ± buffer) narrow the candidate pool in SQL → each remaining car is scored against 11 weighted rules → priority fields dynamically reweight those rules → the Top 5 are ranked, tie-broken, and returned with reasons.

---

## Folder structure

```
drivematch/
├── backend/
│   ├── app/
│   │   ├── __init__.py           # App factory, logging, error handlers
│   │   ├── config.py              # Dev / Test / Prod config classes
│   │   ├── extensions.py          # db, cors singletons
│   │   ├── models/                # Brand, Car (SQLAlchemy)
│   │   ├── api/                   # cars_routes, recommend_routes, meta_routes
│   │   ├── services/               # recommendation_engine, scoring_rules, car_service
│   │   └── utils/                  # constants (enums), validators
│   ├── seed/                       # seed_data.py (69 cars), seed_runner.py
│   ├── tests/                      # pytest suite (scaffolded)
│   ├── requirements.txt
│   └── run.py
├── frontend/
│   └── src/
│       ├── api/                    # axiosClient, carService
│       ├── components/              # Navbar, Footer, CarCard, MatchGauge, form/
│       ├── context/                  # RecommendationContext (form → results handoff)
│       └── pages/                     # HomePage, RecommendationFormPage, ResultsPage, CarDetailsPage
├── docs/
│   ├── API.md                       # Full endpoint reference
│   ├── ENGINEERING_REVIEW.md         # Senior-level production readiness review
│   └── screenshots/                   # Screenshot placeholders + capture guide
└── README.md
```

---

## Installation

### Prerequisites
- Python 3.10+
- Node.js 18+
- npm 9+

### Backend setup
```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Seed the database with 69 cars across 12 brands (idempotent — safe to re-run)
python -m seed.seed_runner

python run.py                     # Runs on http://localhost:5000
```

### Frontend setup
```bash
cd frontend
npm install
cp .env.example .env              # Adjust VITE_API_BASE_URL if your backend runs elsewhere
npm run dev                        # Runs on http://localhost:5173
```

Open `http://localhost:5173` — the form calls the Flask API directly via Axios.

---

## Running the app

| Command | What it does |
|---|---|
| `python run.py` (in `backend/`) | Starts the Flask dev server on port 5000 |
| `npm run dev` (in `frontend/`) | Starts the Vite dev server on port 5173 |
| `npm run build` (in `frontend/`) | Production build to `frontend/dist/` |
| `python -m seed.seed_runner` (in `backend/`) | (Re-)seeds the catalog; skips cars that already exist |

---

## API documentation

Full endpoint reference, request/response shapes, and error codes: **[`docs/API.md`](docs/API.md)**

Quick reference:

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/api/health` | Health check |
| `GET` | `/api/meta` | Dropdown options (brands, fuel types, etc.) |
| `POST` | `/api/recommend` | Core endpoint — preferences in, Top 5 out |
| `GET` | `/api/cars` | Paginated catalog browse |
| `GET` | `/api/cars/<id>` | Single car detail |

---

## Recommendation algorithm

DriveMatch uses **weighted multi-criteria scoring**, not machine learning — a deliberate choice, explained fully in [`docs/ENGINEERING_REVIEW.md`](docs/ENGINEERING_REVIEW.md).

1. **Hard filters** eliminate cars that can't physically work (seating < family size, wrong condition type, budget wildly out of range).
2. **11 scoring rules** — budget fit, fuel match, transmission match, body type match, usage fit, boot space, safety, performance, mileage, brand preference, running cost — each return a 0–100 score.
3. **Dynamic weight redistribution**: setting `safety_priority: High` doesn't just score safety higher — it increases that rule's *weight* in the final formula, and redistributes the difference from other rules. Two users with identical budgets get measurably different rankings based on stated priorities.
4. **Reason generation**: the top 3–4 highest-contributing rules per car become human-readable bullet points, so every recommendation is explainable, not a black box.
5. **Ranking**: sorted by final score, tie-broken by resale value then mileage.

---

## Screenshots

> Placeholders — see [`docs/screenshots/README.md`](docs/screenshots/README.md) for exact filenames and capture instructions.

| Home | Form |
|---|---|
| `docs/screenshots/01-home.png` | `docs/screenshots/02-form.png` |

| Results (Desktop) | Results (Mobile) |
|---|---|
| `docs/screenshots/03-results-desktop.png` | `docs/screenshots/04-results-mobile.png` |

| Car Details |
|---|
| `docs/screenshots/05-car-details.png` |

---

## Testing

`backend/tests/` has a real, passing pytest suite — 23 tests covering both the pure scoring-rule functions and the full `/api/recommend` API contract (validation errors, hard filters, zero-match handling, and a test that proves dynamic priority reweighting actually changes scores).

```bash
cd backend
pip install -r requirements.txt   # includes pytest
pytest tests/ -v
```
```
23 passed in 0.21s
```

Recommended next additions are listed in the engineering review — component tests on the frontend and CI wiring are the highest-leverage next steps.

---

## Future improvements

Beyond the production-readiness gaps in the engineering review, feature-level ideas:
- **Comparison view** — select 2–3 recommended cars and compare specs side-by-side
- **Saved searches** — requires lightweight auth (magic link or OAuth, not a full user system)
- **EMI calculator** — on the car detail page, given down payment and tenure
- **Real-time pricing feed** — replace static seed prices with a licensed data provider integration
- **ML-assisted re-ranking** — once real usage data exists, learn rule weights from click-through/conversion instead of hardcoding them, while keeping the same explainable-reasons UX
- **Image assets** — currently `image_url` is unset; wire up a CDN-hosted image set per model/variant
- **Multi-language support** — Hindi and regional language UI given the target market

---

## Engineering review

A candid, senior-level assessment of what's solid, what's a deliberate v1 tradeoff, and what's needed before a real launch — including the "next 3 PRs" and likely interview questions this project invites: **[`docs/ENGINEERING_REVIEW.md`](docs/ENGINEERING_REVIEW.md)**

---

## License

This project is provided as-is for educational and portfolio purposes. Car pricing/spec data is approximate and for demonstration only — not to be used for actual purchase decisions.
