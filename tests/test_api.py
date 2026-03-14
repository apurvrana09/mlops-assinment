"""
Basic API tests.
"""
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root_endpoint():
    """Test root endpoint returns app information."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "app" in data
    assert "endpoints" in data


def test_health_endpoint():
    """Test health check endpoint."""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "app_name" in data
    assert "vector_store_initialized" in data


def test_calculator_tool():
    """Test calculator tool endpoint."""
    response = client.post(
        "/api/v1/tool/calculate",
        json={"expression": "5 + 3"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "result" in data


def test_system_status_tool():
    """Test system status tool endpoint."""
    response = client.get("/api/v1/tool/system-status")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    assert "components" in data


def test_ask_endpoint_validation():
    """Test ask endpoint with invalid input."""
    response = client.post(
        "/api/v1/ask",
        json={"query": ""}
    )
    assert response.status_code == 422  # Validation error
