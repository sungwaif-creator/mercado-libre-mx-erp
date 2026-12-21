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
