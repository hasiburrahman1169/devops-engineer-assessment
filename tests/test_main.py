from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200

    body = response.json()
    assert body["message"] == "Hello from DevOps Task!"
    assert body["status"] == "running"
    assert body["version"] == "1.0.0"


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_metrics_endpoint():
    client.get("/")
    response = client.get("/metrics")

    assert response.status_code == 200
    assert "text/plain" in response.headers["content-type"]
    assert "http_requests_total" in response.text
    assert "http_errors_total" in response.text
    assert "http_request_duration_seconds" in response.text


def test_not_found_increments_error_metric():
    response = client.get("/route-that-does-not-exist")

    assert response.status_code == 404

    metrics_response = client.get("/metrics")
    assert metrics_response.status_code == 200
    assert 'status="404"' in metrics_response.text
