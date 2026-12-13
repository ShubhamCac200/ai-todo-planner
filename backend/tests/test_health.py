import pytest
from app import create_app


@pytest.fixture
def client():
    """Create a Flask test client for sending simulated HTTP requests."""
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
    })
    with app.test_client() as client:
        yield client


def test_health_check_returns_ok(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"
    assert "running" in data["message"]


def test_echo_valid_message(client):
    response = client.post("/api/health/echo", json={"message": "  Hello Flask  "})
    assert response.status_code == 200
    data = response.get_json()
    assert data["received"] == "Hello Flask"
    assert data["length"] == 11


def test_echo_missing_message_returns_400(client):
    response = client.post("/api/health/echo", json={})
    assert response.status_code == 400
    data = response.get_json()
    assert data["error"] == "Validation Error"


def test_echo_non_json_returns_400(client):
    response = client.post("/api/health/echo", data="plain text")
    assert response.status_code == 400
    data = response.get_json()
    assert data["error"] == "Validation Error"


def test_unknown_route_returns_404_json(client):
    response = client.get("/api/does-not-exist")
    assert response.status_code == 404
    data = response.get_json()
    assert data["error"] == "Not Found"


def test_wrong_method_returns_405_json(client):
    response = client.delete("/api/health")
    assert response.status_code == 405
    data = response.get_json()
    assert data["error"] == "Method Not Allowed"
