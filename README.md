# Juice Shop QA Framework

[![CI](https://github.com/Roman177-png/juice-shop-qa-framework/actions/workflows/ci.yml/badge.svg)](https://github.com/Roman177-png/juice-shop-qa-framework/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.12-blue)
![Playwright](https://img.shields.io/badge/playwright-sync%20API-45ba4b)
![mypy](https://img.shields.io/badge/mypy-strict-blue)

A production-style end-to-end test automation framework for [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/), covering the API, UI, full checkout journeys, accessibility, visual regression and basic security checks.

The goal of this project is not to test Juice Shop exhaustively, but to demonstrate how a test framework for a real product would be structured: layered architecture, typed API contracts, reusable fixtures, and a CI pipeline that produces useful artifacts on every run.

## Tech stack

| Concern | Tool |
|---|---|
| Test runner | pytest, pytest-xdist (parallel execution) |
| Browser automation | Playwright (sync API) |
| API contracts | pydantic v2 |
| Configuration | pydantic-settings (.env) |
| Test data | Faker |
| Accessibility | axe-core via axe-playwright-python |
| Visual regression | Pillow (custom baseline/diff helper) |
| Reporting | Allure |
| Static analysis | ruff, mypy (strict) |
| CI | GitHub Actions, Juice Shop as a service container |

## Architecture

```mermaid
graph TD
    subgraph Tests
        API[tests/api]
        UI[tests/ui]
        E2E[tests/e2e]
        A11Y[tests/a11y]
        VIS[tests/visual]
        SEC[tests/security]
    end

    subgraph "Framework layer (src/)"
        Pages[pages: Page Object Model]
        Components[components: navigation, dialogs, product card]
        Services[api: ApiClient + per-resource services]
        Models[models: pydantic request/response contracts]
        Data[data: Faker-based factories]
        Utils[utils: settings, auth helpers]
    end

    API --> Services
    UI --> Pages
    UI --> Services
    E2E --> Pages
    E2E --> Services
    A11Y --> Pages
    VIS --> Pages
    SEC --> Services
    SEC --> Pages

    Pages --> Components
    Services --> Models
    Pages --> Utils
    Services --> Utils
    UI --> Data
    E2E --> Data
    API --> Data

    Services -->|HTTP| JuiceShop[(OWASP Juice Shop\nDocker container)]
    Pages -->|Playwright| JuiceShop
```

**Fixture hierarchy** mirrors the test tree: `tests/conftest.py` holds genuinely global fixtures (`settings`, `base_url`, session-scoped `customer_storage_state` / `admin_storage_state`); each test subtree (`tests/api`, `tests/ui`, `tests/e2e`, ...) declares the fixtures it specifically needs on top of that, rather than funneling everything through one monolithic conftest.

## Project structure

```
src/
  api/        ApiClient wrapping Playwright's APIRequestContext, one service class per resource
  components/ Reusable UI building blocks (navigation, dialog dismissal, product card)
  data/       Faker-based factories for users, addresses, payment cards, reviews, baskets
  models/     pydantic models for API requests/responses, including a generic Envelope[T]
  pages/      Page Object Model classes, one per screen/dialog
  utils/      Settings, auth helpers (login/registration/storage_state), a11y and visual helpers
tests/
  api/        Registration, login, products, basket, reviews, orders
  ui/         Login, search, product details, basket (component-level UI flows)
  e2e/        Full checkout journey, admin panel access control
  a11y/       axe-core checks on key pages
  visual/     Screenshot-diff regression checks
  security/   SQL injection, XSS, authorization checks (documents actual app behavior)
```

## Getting started

```bash
# 1. Start Juice Shop
docker compose up -d

# 2. Create a virtual environment and install dependencies
python -m venv .venv
source .venv/bin/activate  # .venv\Scripts\activate on Windows
pip install -e ".[dev]"

# 3. Install Playwright browsers
playwright install chromium

# 4. Copy and adjust environment config if needed
cp .env.example .env

# 5. (optional) set up pre-commit hooks
pre-commit install
```

## Running tests

```bash
pytest                       # everything
pytest -m smoke               # fast sanity checks
pytest -m api                 # API layer only
pytest -m ui                  # UI component flows
pytest -m e2e                 # full journeys (checkout, admin)
pytest -m "a11y or visual"    # quality checks
pytest -m security            # documented security behavior
pytest -n auto                # parallel execution across CPU cores
```

Generate and view an Allure report locally:

```bash
pytest --alluredir=allure-results
allure serve allure-results
```

## CI/CD

Every push and pull request to `main` runs two jobs:

1. **lint** — `ruff check`, `ruff format --check`, `mypy --strict`.
2. **test** — spins up Juice Shop as a GitHub Actions service container, installs Playwright with its system dependencies, and runs the full suite in parallel with tracing, screenshots and video retained on failure. The Allure report, Playwright traces/screenshots and visual-regression diffs are uploaded as build artifacts on every run (pass or fail), so a failure can be diagnosed without re-running anything locally.

## Key design decisions

- **Playwright's sync API** over async: this is a test suite, not a web service — sync keeps test code linear and readable, and pytest-playwright's fixtures are built around it.
- **pydantic models for every API contract**, including a generic `Envelope[T]` for the `{status, data}` wrapper Juice Shop uses everywhere. This turns "did the API shape change" into a validation error at the exact point of parsing, instead of a confusing downstream assertion failure.
- **A thin `ApiClient` wrapping `APIRequestContext`**, with one service class per resource (`UsersService`, `BasketService`, ...). Tests never touch HTTP verbs or paths directly, only business-level methods like `basket_service.add_item(...)`.
- **Page Object Model with separated components**: dialog dismissal (welcome banner, cookie consent) and navigation live in their own reusable components instead of being copy-pasted into every page object.
- **Session-scoped `storage_state` fixtures per role** (`customer`, `admin`): logging in once per test session via the API and injecting the resulting JWT into `localStorage` is an order of magnitude faster than driving the login form in every test that needs to be authenticated, and it decouples UI test setup from the login form's own correctness.
- **API-seeded E2E state**: the full checkout test adds the basket item via the API before handing off to the UI for the part actually under test (the multi-step checkout flow itself). This keeps the test focused and fast without weakening what it verifies.
- **A custom Pillow-based visual regression helper** instead of a third-party visual-testing SaaS: for a single-screenshot-per-check use case, a mean per-channel pixel diff against a committed baseline (with a tolerance threshold) is easy to reason about, has no external dependency, and keeps diff images as plain CI artifacts.
- **Filtering axe-core violations to `critical`/`serious` impact**: real-world applications rarely reach zero accessibility violations at every impact level; gating on the impact levels that actually block users keeps the check meaningful instead of permanently red or silently ignored.
- **Security tests assert actual behavior, not "secure by default"**: Juice Shop is intentionally vulnerable, so a test asserting "login must reject SQL injection" would be simply wrong for this application. These tests document the real, current behavior (e.g. the classic `' or 1=1--` login bypass), which is what a security regression suite for an intentionally-vulnerable app should do.

## Known limitations and possible extensions

- Only Chromium runs in CI by default; Firefox, WebKit and a mobile viewport are one GitHub Actions matrix axis away but were left out to keep CI feedback fast for this iteration.
- Visual regression baselines are committed images; reviewing and re-approving them after an intentional UI change is a manual step, by design — auto-approving diffs would defeat the point of the check.
- The security suite is illustrative (three classes of issue), not a security audit; a real audit would use a dedicated DAST tool against this same environment.
