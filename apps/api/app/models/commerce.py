import uuid
from datetime import datetime
from decimal import Decimal
from sqlalchemy import DateTime, ForeignKey, Numeric, String, UniqueConstraint, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base


class MarketplaceOrder(Base):
    __tablename__ = "marketplace_orders"
    __table_args__ = (UniqueConstraint("store_id", "external_order_id"),)
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("tenants.id", ondelete="RESTRICT"), nullable=False, index=True)
    company_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("companies.id", ondelete="RESTRICT"), nullable=False, index=True)
    store_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("stores.id", ondelete="RESTRICT"), nullable=False, index=True)
    external_order_id: Mapped[str] = mapped_column(String(100), nullable=False)
    order_status: Mapped[str] = mapped_column(String(40), nullable=False)
    order_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, index=True)
    currency: Mapped[str] = mapped_column(String(3), default="MXN", nullable=False)
    order_amount: Mapped[Decimal] = mapped_column(Numeric(18, 4), default=0, nullable=False)
    paid_amount: Mapped[Decimal] = mapped_column(Numeric(18, 4), default=0, nullable=False)
    refund_amount: Mapped[Decimal] = mapped_column(Numeric(18, 4), default=0, nullable=False)
    net_sales: Mapped[Decimal] = mapped_column(Numeric(18, 4), default=0, nullable=False)
    data_mode: Mapped[str] = mapped_column(String(16), default="SIMULATED", nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)


class OrderLine(Base):
    __tablename__ = "order_lines"
    __table_args__ = (UniqueConstraint("order_id", "external_line_id"),)
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("tenants.id", ondelete="RESTRICT"), nullable=False, index=True)
    order_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("marketplace_orders.id", ondelete="RESTRICT"), nullable=False, index=True)
    marketplace_item_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("marketplace_items.id", ondelete="SET NULL"))
    internal_sku_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("internal_skus.id", ondelete="SET NULL"), index=True)
    external_line_id: Mapped[str] = mapped_column(String(100), nullable=False)
    quantity: Mapped[Decimal] = mapped_column(Numeric(18, 4), nullable=False)
    unit_price: Mapped[Decimal] = mapped_column(Numeric(18, 4), nullable=False)
    gross_amount: Mapped[Decimal] = mapped_column(Numeric(18, 4), nullable=False)
    refunded_amount: Mapped[Decimal] = mapped_column(Numeric(18, 4), default=0, nullable=False)
    net_amount: Mapped[Decimal] = mapped_column(Numeric(18, 4), default=0, nullable=False)


class OrderPayment(Base):
    __tablename__ = "order_payments"
    __table_args__ = (UniqueConstraint("store_id", "external_payment_id"),)
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("tenants.id", ondelete="RESTRICT"), nullable=False, index=True)
    store_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("stores.id", ondelete="RESTRICT"), nullable=False)
    order_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("marketplace_orders.id", ondelete="RESTRICT"), nullable=False, index=True)
    external_payment_id: Mapped[str] = mapped_column(String(100), nullable=False)
    amount: Mapped[Decimal] = mapped_column(Numeric(18, 4), nullable=False)
    currency: Mapped[str] = mapped_column(String(3), nullable=False)
    fx_rate: Mapped[Decimal | None] = mapped_column(Numeric(20, 10))
    fx_source: Mapped[str | None] = mapped_column(String(80))
    mxn_amount: Mapped[Decimal | None] = mapped_column(Numeric(18, 4))
    payment_status: Mapped[str] = mapped_column(String(32), nullable=False)
    paid_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    data_mode: Mapped[str] = mapped_column(String(16), default="SIMULATED", nullable=False)


class OrderRefund(Base):
    __tablename__ = "order_refunds"
    __table_args__ = (UniqueConstraint("store_id", "external_refund_id"),)
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("tenants.id", ondelete="RESTRICT"), nullable=False, index=True)
    store_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("stores.id", ondelete="RESTRICT"), nullable=False)
    order_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("marketplace_orders.id", ondelete="RESTRICT"), nullable=False, index=True)
    external_refund_id: Mapped[str] = mapped_column(String(100), nullable=False)
    amount: Mapped[Decimal] = mapped_column(Numeric(18, 4), nullable=False)
    currency: Mapped[str] = mapped_column(String(3), nullable=False)
    refunded_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    reason: Mapped[str | None] = mapped_column(String(300))
    data_mode: Mapped[str] = mapped_column(String(16), default="SIMULATED", nullable=False)
