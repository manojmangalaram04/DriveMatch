# Engineering Review — Production Readiness

This is an honest, senior-level assessment of the current codebase: what's solid, what's a deliberate v1 tradeoff, and what a production deployment would need on top of it. Written for reviewers, interviewers, or your future self before a real launch.

## What's already solid

- **Separation of concerns**: routes → services → models is respected throughout. The recommendation engine has zero knowledge of Flask or HTTP — it's a pure function of `(prefs, catalog) → results`, which makes it trivially unit-testable and reusable outside the API (CLI, batch scoring, notebooks).
- **Explainability by design**: every score is traceable to a named rule with a weight and a contribution value — not a black box. This matters more than raw accuracy for a recommendation product because trust comes from the "why," not just the "what."
- **N+1 queries eliminated**: `joinedload(Car.brand)` is applied everywhere the brand name is read in a loop (recommendation scoring, catalog browsing), so listing 69 cars costs 1 query, not 70.
- **Input validation is centralized** in one module (`validators.py`) with field-level error messages, not scattered `if` checks across routes.
- **Consistent error contract**: every error path (validation, 404, 500, engine failure) returns the same `{error, message, code, field}` shape, which is what makes a frontend's generic error handling actually work.

## Known v1 tradeoffs (and why they're acceptable for now)

| Tradeoff | Why it's fine for v1 | What production needs |
|---|---|---|
| SQLite | Zero-config, fine for a read-heavy ~70-row catalog | Postgres for concurrent writes, better indexing, managed backups |
| No authentication | Recommendations are stateless and don't need identity | Add auth only if you introduce saved searches / user profiles |
| No rate limiting | Low-traffic demo | Flask-Limiter or an API gateway (e.g. Cloudflare) before public launch |
| `db.create_all()` in seed script | Fast to bootstrap | Replace with Alembic migrations (`flask db migrate`) the moment schema changes post-launch |
| No caching | Catalog is small enough to score in milliseconds | Redis cache on `/meta` (rarely changes) if traffic grows |
| CORS `origins: "*"` | Convenient for local dev | Lock to your actual frontend domain(s) in production config |
| Flask dev server (`app.run`) | Fine for development | Gunicorn/uWSGI behind Nginx, or a managed platform (Render, Railway, Fly.io) |

## Gaps to close before a real launch

1. **Automated tests — now in place, worth extending.** `backend/tests/` has 23 passing tests: one set of pure unit tests per scoring rule (`test_scoring_rules.py`), and integration tests against the live `/api/recommend` and other endpoints (`test_recommend_api.py`) covering valid requests, validation errors, the zero-match fallback, and — notably — a test that proves the dynamic priority-reweighting actually moves scores, not just that the endpoint returns 200. Worth extending: performance/mileage rule unit tests (only budget/fuel/transmission/body/safety/brand are covered so far), and frontend component tests (form validation logic, results rendering from a mocked API response).
2. **CI pipeline.** A GitHub Actions workflow that runs `pytest` + `npm run build` on every PR is the single highest-leverage addition for a portfolio project — it signals "this isn't just a one-off script."
3. **Environment-based secrets.** `SECRET_KEY` currently defaults to a dev string — fine locally, but must be a required env var with no fallback in `ProductionConfig` (it already requires `DATABASE_URL`; extend the same pattern to `SECRET_KEY`).
4. **Structured logging / observability.** Current logging is basic `logging.basicConfig`. For production, prefer structured JSON logs (so they're queryable in a log aggregator) and add a request-ID middleware for tracing.
5. **API versioning.** Routes are currently unversioned (`/api/recommend`). Prefixing with `/api/v1/` now costs nothing and avoids breaking clients later.
6. **Data freshness.** The seed data is a point-in-time snapshot with approximate prices. A real product needs either a manual update cadence (documented, e.g. quarterly) or an ingestion pipeline from a licensed data provider — don't scrape.
7. **Frontend error boundaries.** Add a top-level React error boundary so a single component crash doesn't blank the whole app.
8. **Accessibility pass.** Buttons/inputs already use `aria-pressed` and visible focus rings, but a full audit (axe-core, keyboard-only walkthrough, screen reader pass on the form) is worth doing before calling this "production."
9. **Dockerization.** A `Dockerfile` per service + `docker-compose.yml` for local dev would make onboarding and deployment consistent — currently the setup relies on the developer's local Python/Node versions matching.

## If this were a take-home interview submission

An interviewer would likely ask:
- *"Why rule-based instead of ML?"* — Be ready to explain the explainability tradeoff (see recommendation-logic design doc) and that there's no training data yet — this is a good answer, not a weakness, if you can articulate it.
- *"How would this scale to 10,000 cars?"* — The scoring loop is O(n) per request and runs in-process; at that scale you'd want to pre-filter more aggressively in SQL (the hard filters already do this) and potentially cache `catalog_max_mileage` / `catalog_max_service_cost` instead of recomputing per request.
- *"What happens if two rules disagree?"* — Walk through the weighted-sum + dynamic reweighting logic and the tie-breaking rule (resale value → mileage).
- *"Show me a failing test."* — Have at least one test written and demonstrably red→green before the interview, not just described in a doc.

## Suggested next 3 PRs, in priority order

1. Dockerfile + docker-compose for one-command local setup (`docker compose up`).
2. Alembic migrations to replace `db.create_all()`.
3. Extend rule test coverage to performance/mileage/usage-fit rules and add frontend component tests.

*(CI is already wired up — see `.github/workflows/ci.yml`, which runs the pytest suite and the frontend build on every push/PR.)*
