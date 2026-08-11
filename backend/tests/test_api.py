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

def test_tutor_status():
    response = client.get("/api/tutor/status")
    assert response.status_code == 200
    data = response.json()
    assert "has_env_key" in data
