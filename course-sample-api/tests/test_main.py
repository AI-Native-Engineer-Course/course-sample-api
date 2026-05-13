"""Tests for course-sample-api. All four are designed to pass on a clean clone.

The pipeline only requires one passing test, but four gives students realistic
output to look at when they generate the test job and inspect the summary.
"""
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint_returns_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_list_products_returns_three_items():
    response = client.get("/products")
    assert response.status_code == 200
    body = response.json()
    assert isinstance(body, list)
    assert len(body) == 3
    assert {"id", "name", "price"} <= set(body[0].keys())


def test_get_product_by_id_returns_correct_product():
    response = client.get("/products/2")
    assert response.status_code == 200
    body = response.json()
    assert body["id"] == 2
    assert body["name"] == "Gadget"
    assert body["price"] == 19.99


def test_get_product_returns_404_when_not_found():
    response = client.get("/products/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Product not found"}
