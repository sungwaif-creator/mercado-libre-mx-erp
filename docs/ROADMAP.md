# Product roadmap

## Functional modules
- Executive dashboard and multi-store portfolio
- Platform connection center
- Catalog, internal SKU and marketplace Item ID mapping
- Orders, payments, refunds and settlement reconciliation
- Inventory positions: Full sellable, Full unsellable, own warehouse and in-transit
- FIFO receipt lots and cost allocation
- Fees, FX and profitability
- Advertising performance and attribution
- Replenishment recommendations
- Product lifecycle and owner performance
- Data quality center
- Supervisor-only exception reports and AI recommendations
- Approval inbox, employee tasks and correction requests
- Period close and immutable financial snapshots

## Metric definitions
- ACOS = ad spend / attributed ad sales; N/A if denominator is zero or unavailable.
- ROAS = attributed ad sales / ad spend; N/A if ad spend is zero.
- TACOS = ad spend / total net sales; N/A if net sales are zero or unavailable.
- CTR = clicks / impressions; CPC = ad spend / clicks.
- Keep attributed ad sales separate from total sales; never add them together.
- Formulas and edge cases must be versioned in code before production use.
