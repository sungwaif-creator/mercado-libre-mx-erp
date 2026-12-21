from decimal import Decimal
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.commerce import OrderLine
from app.models.inventory import FIFOCostAllocation, InventoryPosition, ReceiptLot, StockMovement


class InsufficientStockError(Exception):
    pass


def plan_fifo_allocations(lots, requested_quantity: Decimal):
    """Pure FIFO planner. Lots are ordered by received_at then stable ID."""
    if requested_quantity <= 0:
        raise ValueError("Requested quantity must be greater than zero")
    remaining = requested_quantity
    allocations = []
    ordered = sorted(lots, key=lambda lot: (lot.received_at, str(lot.id)))
    for lot in ordered:
        available = Decimal(lot.remaining_quantity)
        if available <= 0:
            continue
        take = min(available, remaining)
        allocations.append((lot, take, Decimal(lot.mxn_unit_cost)))
        remaining -= take
        if remaining == 0:
            break
    if remaining > 0:
        raise InsufficientStockError(f"Insufficient FIFO stock. Short by {remaining}.")
    return allocations


def allocate_fifo_for_order_line(
    db: Session,
    *,
    tenant_id,
    warehouse_id,
    order_line_id,
    requested_quantity: Decimal,
):
    """Lock eligible receipt lots and create immutable cost-allocation rows.

    Caller owns the transaction and must commit/rollback. No partial allocation
    is written when available quantity is insufficient.
    """
    order_line = db.execute(
        select(OrderLine).where(
            OrderLine.id == order_line_id,
            OrderLine.tenant_id == tenant_id,
        ).with_for_update()
    ).scalar_one_or_none()
    if order_line is None:
        raise ValueError("Order line not found in this tenant")
    if order_line.internal_sku_id is None:
        raise ValueError("Order line must be mapped to an internal SKU before costing")
    existing = db.execute(
        select(FIFOCostAllocation.id).where(
            FIFOCostAllocation.tenant_id == tenant_id,
            FIFOCostAllocation.order_line_id == order_line_id,
        ).limit(1)
    ).first()
    if existing:
        raise ValueError("FIFO cost allocation already exists for this order line")

    lots = db.execute(
        select(ReceiptLot).where(
            ReceiptLot.tenant_id == tenant_id,
            ReceiptLot.warehouse_id == warehouse_id,
            ReceiptLot.internal_sku_id == order_line.internal_sku_id,
            ReceiptLot.remaining_quantity > 0,
        ).order_by(ReceiptLot.received_at, ReceiptLot.id).with_for_update()
    ).scalars().all()

    plan = plan_fifo_allocations(lots, Decimal(requested_quantity))
    position = db.execute(
        select(InventoryPosition).where(
            InventoryPosition.tenant_id == tenant_id,
            InventoryPosition.warehouse_id == warehouse_id,
            InventoryPosition.internal_sku_id == order_line.internal_sku_id,
        ).with_for_update()
    ).scalar_one_or_none()
    if position is None:
        raise InsufficientStockError("Inventory position does not exist")
    available_position = Decimal(position.quantity_on_hand) - Decimal(position.quantity_reserved) - Decimal(position.quantity_unavailable)
    if available_position < Decimal(requested_quantity):
        raise InsufficientStockError("Available inventory position does not contain the requested quantity")

    created = []
    for lot, quantity, unit_cost in plan:
        lot.remaining_quantity = Decimal(lot.remaining_quantity) - quantity
        allocation = FIFOCostAllocation(
            tenant_id=tenant_id,
            order_line_id=order_line_id,
            receipt_lot_id=lot.id,
            quantity_allocated=quantity,
            unit_cost_mxn=unit_cost,
            total_cost_mxn=quantity * unit_cost,
        )
        db.add(allocation)
        db.add(StockMovement(
            tenant_id=tenant_id,
            warehouse_id=warehouse_id,
            internal_sku_id=order_line.internal_sku_id,
            receipt_lot_id=lot.id,
            movement_type="SALE_FIFO_ISSUE",
            quantity_delta=-quantity,
            reference_type="ORDER_LINE",
            reference_id=str(order_line_id),
            reason="FIFO cost allocation for confirmed sale",
        ))
        created.append(allocation)
    position.quantity_on_hand = Decimal(position.quantity_on_hand) - Decimal(requested_quantity)
    return created
