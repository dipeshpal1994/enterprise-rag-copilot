from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app, headers={"x-api-key": "local-development-key"})


def test_health_endpoints() -> None:
    assert client.get("/health/live").json() == {"status": "alive"}
    assert client.get("/health/ready").status_code == 200


def test_protected_endpoint_requires_key() -> None:
    anonymous = TestClient(app)
    assert anonymous.post("/v1/query", json={}).status_code == 401


def test_ingest_and_grounded_query() -> None:
    document = {
        "tenant_id": "demo",
        "document_id": "policy",
        "text": "Refunds are accepted within 30 days.\n\nShipping takes five days.",
    }
    assert client.post("/v1/documents", json=document).status_code == 202
    response = client.post(
        "/v1/query", json={"tenant_id": "demo", "question": "When are refunds accepted?", "top_k": 3}
    )
    assert response.status_code == 200
    assert response.json()["grounded"] is True
    assert response.json()["citations"]


def test_tenant_isolation() -> None:
    response = client.post("/v1/query", json={"tenant_id": "other", "question": "refund policy", "top_k": 3})
    assert response.json()["grounded"] is False
