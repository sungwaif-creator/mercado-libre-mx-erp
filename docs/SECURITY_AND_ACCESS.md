# Security and access baseline

## Roles

- **GENERAL_SUPERVISOR**: sole business approver; approves critical actions; only role allowed to amend formal business records manually.
- **EMPLOYEE**: reads authorized operational data, performs assigned tasks and submits correction requests. Cannot directly edit official records.
- **SYSTEM_ADMIN**: technical maintenance only. No implied business approval or business-data amendment privilege.

The application must enforce one active General Supervisor per company. Do not implement a generic manager role with parallel approval authority.

## Correction workflow

A correction request stores entity type/id, field, original value snapshot, proposed value, reason, requester and timestamps. The supervisor approves or rejects it. Approved changes are applied by a controlled application service and recorded in an append-only audit event with before/after values.

## Exception report confidentiality

Exception reports and full AI analysis are supervisor-only. When approved, the supervisor may create a task containing only the information necessary for an employee to execute it. The employee must not gain access to the source report through API, URL guessing, search, export or notifications.

## Audit

Audit events record actor, role, action, target, timestamp, reason, request/correlation ID and before/after snapshots where applicable. Application code must not provide ordinary update/delete paths for audit records.

## Secrets

Use environment variables or a secrets manager. Encrypt OAuth access/refresh tokens using a managed encryption key. Never store tokens in logs or frontend storage.
