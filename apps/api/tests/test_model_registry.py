def test_expected_core_tables_are_registered():
    from app.db.base import Base
    import app.models  # noqa: F401

    expected = {
        "tenants", "companies", "users", "stores", "internal_skus",
        "marketplace_items", "sku_item_mappings", "marketplace_orders",
        "order_lines", "order_payments", "order_refunds", "warehouses",
        "inventory_positions", "receipt_lots", "stock_movements",
        "fifo_cost_allocations", "audit_events", "correction_requests",
        "approval_decisions", "employee_tasks",
    }
    assert expected.issubset(set(Base.metadata.tables))
