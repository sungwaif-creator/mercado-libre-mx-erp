from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_demo_data_is_explicitly_simulated():
    response = client.get("/api/v1/demo/overview")
    assert response.status_code == 200
    payload = response.json()
    assert payload["data_mode"] == "SIMULATED"
    assert payload["sales"]["net_sales"] == payload["sales"]["paid_amount"] - payload["sales"]["refund_amount"]
