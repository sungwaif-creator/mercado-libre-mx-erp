# Architecture baseline

## Shape

Use a modular monolith initially. Keep domain modules independently testable and communicate through application services/events; do not split into microservices prematurely.

- `apps/web`: Vue 3 browser interface.
- `apps/api`: FastAPI HTTP API and domain/application services.
- PostgreSQL: authoritative business data.
- Redis/Celery: asynchronous sync, report and AI jobs.
- Platform adapters: isolated behind a connector interface.
- AI adapter: analysis and recommendation only; domain services own calculations and mutations.

## Core bounded contexts

1. Identity and access
2. Organization and stores
3. Catalog and SKU mapping
4. Orders, payments and refunds
5. Inventory and FIFO costing
6. Fees, FX and profitability
7. Advertising and analytics
8. Settlements and reconciliation
9. Approvals, tasks and audit
10. Data quality and exception reporting
11. Platform connection center
12. AI recommendations

## Data isolation

Include `tenant_id` on business-owned entities from the beginning to preserve a future migration path to multi-company isolation. The first release operates one company only; SaaS tenant onboarding is out of scope. Enforce tenant scope in the service/repository layer and later add PostgreSQL row-level security as defense in depth.

## Money and time

Store monetary values as fixed precision decimals, never binary floats. Preserve original currency, transaction timestamp, FX rate, FX source and MXN reporting amount. Never recalculate historical transactions using today's FX rate.

Store timestamps in UTC; render in the user's configured timezone. Mexico business reporting should make the reporting timezone explicit.

## Data provenance

Every imported or manually created operational record carries provenance: `SIMULATED`, `MANUAL` or `PLATFORM`, plus source reference and import batch where relevant.

## Security boundaries

- Exactly one active General Supervisor role-holder for the company.
- General Supervisor is the only business role permitted to approve critical actions and manually amend formal records.
- Employees have scoped read access, task execution and correction-request submission.
- Technical administrators manage deployment and infrastructure but do not gain business approval rights by virtue of technical access.
- Supervisor exception reports are not exposed to employee APIs, search, exports or notifications.
- Secrets and platform tokens are encrypted at rest; never commit credentials.
