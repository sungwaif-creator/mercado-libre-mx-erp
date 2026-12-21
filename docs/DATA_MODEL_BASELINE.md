# Data model baseline

Schemas are introduced through versioned Alembic migrations. All business entities are tenant-scoped and monetary values use fixed-precision decimals.

## Organization and access
tenant, company, user, role assignment, store, audit event. Exactly one active General Supervisor per tenant, enforced by a PostgreSQL partial unique index.

## Catalog
internal SKU, marketplace item, SKU-item mapping, product owner, supplier. An internal SKU can map to multiple store-specific marketplace Item IDs.

## Commerce
marketplace order, order line, payment, refund, settlement and settlement line. Preserve order amount, paid amount, refund amount and net sales independently. Payment records retain original currency, historical FX rate/source and MXN equivalent.

## Inventory and costing
warehouse, inventory position, stock movement, receipt lot, FIFO cost allocation and return disposition. Warehouse types include FULL, OWN and IN_TRANSIT. Receipt lots preserve received timestamp, original quantity, remaining quantity, purchase cost, landed unit cost and MXN unit cost.

FIFO allocation is ordered by receipt timestamp and stable lot ID, locks eligible lots during allocation, checks available inventory excluding reserved/unavailable quantities, prevents duplicate allocation for an order line, and writes a traceable cost-allocation row plus stock movement for each consumed lot. Allocation service does not commit; the caller owns the transaction.

## Finance
expense, fee transaction, FX rate snapshot, allocation rule, financial period, period close snapshot.

## Advertising and analytics
campaign, ad group, ad item, daily performance fact, metric definition/version.

## Governance
correction request, approval decision, employee task, exception report, AI recommendation and append-only audit event. Employees submit proposed corrections; supervisor review is recorded separately. Arbitrary field mutation is not exposed through the generic correction endpoint.

## Platform connectivity
platform, connection, store authorization, encrypted credential reference, sync job, sync cursor, external ID mapping, webhook event.

Every operational fact carries provenance (SIMULATED, MANUAL or PLATFORM) and source identifiers where applicable. Historical facts and cost allocations must remain traceable and must not be silently rewritten.
