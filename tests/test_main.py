from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_read_items_empty():
    """Initially, items list should be empty"""
    response = client.get("/items")
    assert response.status_code == 200
    assert response.json() == []


def test_add_item():
    """Add an item and verify"""
    response = client.post("/items", params={"name": "TestItem"})
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "TestItem"

    # Verify item is now in list
    response = client.get("/items")
    assert response.status_code == 200
    items = response.json()
    assert any(item["name"] == "TestItem" for item in items)
