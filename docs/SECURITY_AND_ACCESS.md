# Security and access baseline

## Roles
- **GENERAL_SUPERVISOR**: sole business approver; approves critical actions; only role allowed to amend formal business records manually.
- **EMPLOYEE**: reads authorized operational data, performs assigned tasks and submits correction requests. Cannot directly edit official records.
- **SYSTEM_ADMIN**: technical maintenance only. No implied business approval or business-data amendment privilege.

PostgreSQL enforces at most one active General Supervisor per tenant with a partial unique index. The initial supervisor is created through a one-time bootstrap script using environment variables; credentials must never be committed.

## Authentication
Passwords are hashed with Argon2 through pwdlib. Access tokens are signed JWTs with expiry and tenant claims. Production must replace the development JWT secret, use HTTPS, rotate secrets and implement token revocation/session management before broad deployment.

## Correction workflow
A correction request stores entity type/id, field, original value snapshot, proposed value, reason, requester and timestamps. The supervisor approves or rejects it. Approved changes must be applied by a controlled application service and recorded in an audit event with before/after values.

## Exception report confidentiality
Exception reports and full AI analysis are supervisor-only. When approved, the supervisor may create a task containing only the information necessary for an employee to execute it. The employee must not gain access to the source report through API, URL guessing, search, export or notifications.

## Audit
Audit events record actor, role, action, target, timestamp, reason, request/correlation ID and before/after snapshots. Ordinary application APIs must not provide update/delete paths for audit records.

## Secrets
Use environment variables or a secrets manager. Encrypt OAuth access/refresh tokens using a managed encryption key. Never store tokens in logs or frontend storage.
