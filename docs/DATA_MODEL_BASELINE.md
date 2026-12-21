# Data model baseline

Detailed schemas will be introduced through versioned Alembic migrations.

## Organization and access
tenant, company, user, role assignment, store, audit event. Exactly one active General Supervisor per company.

## Catalog
internal SKU, marketplace item, SKU-item mapping, product owner, supplier.

## Commerce
order, order line, payment, refund, refund line, settlement, settlement line.

## Inventory and costing
warehouse, inventory position, stock movement, receipt, receipt line, FIFO cost layer, sale cost allocation, return disposition.

## Finance
expense, fee transaction, FX rate snapshot, allocation rule, financial period, period close snapshot.

## Advertising and analytics
campaign, ad group, ad item, daily performance fact, metric definition/version.

## Governance
correction request, approval decision, employee task, exception report, AI recommendation.

## Platform connectivity
platform, connection, store authorization, encrypted credential reference, sync job, sync cursor, external ID mapping, webhook event.

All business entities are tenant-scoped. Operational facts carry provenance and source identifiers. Use fixed-precision decimals for money. FIFO layers and financial close snapshots remain traceable and auditable.
