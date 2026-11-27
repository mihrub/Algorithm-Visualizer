import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_get_algorithms():
    response = client.get("/api/algorithms")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    first = data[0]
    assert "id" in first
    assert "name" in first
    assert "category" in first

def test_trace_algorithm_bubble_sort():
    response = client.post("/api/trace", json={
        "algorithm_id": "bubble-sort",
        "input_data": [5, 2, 8, 1, 9]
    })
    assert response.status_code == 200
    data = response.json()
    assert "steps" in data
    assert len(data["steps"]) > 0

def test_complexity_endpoint():
    response = client.get("/api/complexity/bubble-sort")
    assert response.status_code == 200
    data = response.json()
    assert "data" in data
    assert len(data["data"]) > 0

def test_ai_tutor_endpoints_are_gone():
    # Removed before launch: they spent the server's Gemini key for any caller.
    assert client.get("/api/tutor/status").status_code == 404
    assert client.post("/api/tutor/chat", json={"algorithm_id": "bubble-sort", "message": "hi"}).status_code == 404


def test_oversized_custom_input_is_refused():
    response = client.post("/api/trace", json={"algorithm_id": "bubble-sort", "input_data": list(range(10000))})
    assert response.status_code == 200
    assert "too large" in response.json()["error"]


def test_cors_allows_reads_without_credentials():
    response = client.options("/api/algorithms", headers={"Origin": "https://example.com", "Access-Control-Request-Method": "GET"})
    assert response.headers.get("access-control-allow-origin") == "*"
    assert "access-control-allow-credentials" not in response.headers
