from datetime import datetime, timezone, timedelta
from decimal import Decimal
from types import SimpleNamespace
import pytest
from app.services.fifo import plan_fifo_allocations, InsufficientStockError


def lot(lot_id, days_old, qty, unit_cost):
    return SimpleNamespace(
        id=lot_id,
        received_at=datetime(2026, 1, 1, tzinfo=timezone.utc) + timedelta(days=days_old),
        remaining_quantity=Decimal(qty),
        mxn_unit_cost=Decimal(unit_cost),
    )


def test_fifo_consumes_oldest_lot_first_and_splits_quantity():
    newer = lot("b", 10, "8", "20")
    older = lot("a", 1, "3", "15")
    plan = plan_fifo_allocations([newer, older], Decimal("5"))
    assert [(str(x[0].id), x[1], x[2]) for x in plan] == [
        ("a", Decimal("3"), Decimal("15")),
        ("b", Decimal("2"), Decimal("20")),
    ]


def test_fifo_rejects_insufficient_quantity_without_partial_plan():
    lots = [lot("a", 1, "2", "15")]
    with pytest.raises(InsufficientStockError):
        plan_fifo_allocations(lots, Decimal("3"))


def test_fifo_rejects_zero_or_negative_quantity():
    with pytest.raises(ValueError):
        plan_fifo_allocations([], Decimal("0"))
