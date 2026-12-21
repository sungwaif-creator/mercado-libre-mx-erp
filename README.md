# Mercado Libre México ERP

Internal multi-store ERP for a Mexico-based Mercado Libre operating company.

> Development mode: platform integrations are initially simulated. No live Mercado Libre API credentials or store authorization are required for core development.

## Product principles

- Modular monolith first; keep platform connectors and AI services behind explicit boundaries.
- PostgreSQL is the system of record.
- MXN is the default reporting currency; preserve transaction currency, historical FX rate and converted amount.
- Sales reporting defaults to net sales after refunds while preserving order, paid and refund amounts separately.
- Inventory cost is FIFO by receipt lot. Never silently rewrite historical cost allocations.
- One General Supervisor is the sole business approver and the only role allowed to modify formal business records manually.
- Employees execute assigned tasks and submit correction requests; they do not directly edit official records.
- System administrators maintain infrastructure and do not inherit business approval rights.
- AI produces analysis and recommendations; deterministic application services calculate financial metrics. High-impact actions require supervisor approval.
- Backups: daily, at least 30 days retention, encrypted off-site copy, RPO <= 24h and RTO <= 8h.

## Planned stack

- Frontend: Vue 3 + TypeScript + Vite + ECharts
- Backend: Python + FastAPI + SQLAlchemy + Alembic
- Database: PostgreSQL
- Background jobs/cache: Redis + Celery
- Local-first deployment: Docker Compose

## Repository layout

```
apps/
  api/                 FastAPI application
  web/                 Vue application
docs/
  architecture/
  product/
  security/
infra/
  docker/
  scripts/
```

## Quick start

The first engineering milestone establishes the application skeleton and local development environment. See [docs/DEVELOPMENT_PLAN.md](docs/DEVELOPMENT_PLAN.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Data modes

Every record imported or generated during development must be distinguishable as one of:
- `SIMULATED`: generated test/demo data
- `MANUAL`: entered by an authorized workflow
- `PLATFORM`: received from an authenticated platform connector

Simulated data must never be presented as actual business data.

## Status

- [x] Private repository verified
- [x] Initial product and architecture baseline
- [ ] Backend and frontend application skeleton
- [ ] Database schema and migrations
- [ ] Authentication, roles and approval workflow
- [ ] Simulated platform connector
- [ ] Automated tests and local deployment
- [ ] Later: per-store OAuth and live platform synchronization


## Run locally

Requirements: Docker Desktop with Docker Compose.

```bash
cp .env.example .env
docker compose up --build
```

- Web UI: http://localhost:5173
- API docs: http://localhost:8000/docs
- Health check: http://localhost:8000/api/v1/health

The Compose database password is for local development only. Replace all development credentials and configure managed secrets before any shared or production deployment. The API currently exposes a demo endpoint only; authentication and production business workflows are not implemented yet.

## Tests

```bash
cd apps/api
pip install -r requirements.txt
PYTHONPATH=. pytest -q
```


## Identity and database foundation

The API now includes the initial tenant/company/user/store, SKU/marketplace-item mapping and governance schema, Alembic migration configuration, Argon2 password hashing, expiring JWT access tokens, login/current-user endpoints and correction-request submission/review endpoints.

Create the first supervisor only after the database is running. Supply these values as environment variables to the one-time bootstrap script:
- `INITIAL_TENANT_SLUG`
- `INITIAL_TENANT_NAME`
- `INITIAL_COMPANY_NAME`
- `INITIAL_SUPERVISOR_EMAIL`
- `INITIAL_SUPERVISOR_NAME`
- `INITIAL_SUPERVISOR_PASSWORD` (minimum 14 characters)

Example command (replace placeholders; do not commit real credentials):

```bash
docker compose exec -e INITIAL_TENANT_SLUG=company-main -e INITIAL_TENANT_NAME="Main Company" -e INITIAL_COMPANY_NAME="Legal Company Name" -e INITIAL_SUPERVISOR_EMAIL="admin@example.com" -e INITIAL_SUPERVISOR_NAME="General Supervisor" -e INITIAL_SUPERVISOR_PASSWORD="REPLACE_WITH_LONG_SECRET" api python -m scripts.create_initial_supervisor
```

The correction review endpoint records the supervisor decision and audit trail. It deliberately does not apply arbitrary field changes yet; applying approved corrections will be implemented through entity-specific validated services to prevent unsafe generic database writes.


## Current implementation status

- [x] Tenant, company, user and store data models
- [x] Internal SKU, marketplace Item and cross-store SKU mapping
- [x] Order, order line, payment and refund data models
- [x] Warehouse, inventory position, receipt lot and stock movement models
- [x] FIFO allocation planner and transactional allocation service
- [x] Argon2 password hashing, JWT login and current-user endpoint
- [x] Supervisor-only correction review list and review decision audit
- [x] Initial Alembic schema migration and unit tests for security, permissions and FIFO planning
- [ ] Run Docker-based migration and test suite in a real development environment (GitHub Actions workflow is being queued/executed)
- [ ] Employee task API and supervisor approval inbox UI
- [x] Order, payment and refund data models
- [x] FIFO receipt-lot allocation service with stock movement traceability
- [ ] Finance fees, settlement reconciliation and period close
- [ ] Full order/inventory workflows and frontend modules
