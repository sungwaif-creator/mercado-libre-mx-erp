from fastapi import APIRouter

router = APIRouter(prefix="/demo", tags=["demo"])


@router.get("/overview")
def demo_overview():
    """Clearly labeled demo payload; never use as actual operating data."""
    return {
        "data_mode": "SIMULATED",
        "currency": "MXN",
        "sales": {
            "order_amount": 125000.00,
            "paid_amount": 118500.00,
            "refund_amount": 3500.00,
            "net_sales": 115000.00,
        },
        "notice": "SIMULATED demo values only. Not connected to Mercado Libre.",
    }
