"""
Tests for items API endpoints.

Demonstrates:
- Testing the full stack (router → service → repository → model)
- Tenant isolation testing
- CRUD operations
"""

import uuid

import pytest
from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)

# Test tenant ID
TENANT_ID = str(uuid.uuid4())
HEADERS = {"X-Tenant-ID": TENANT_ID}


def test_create_item() -> None:
    """Test creating an item."""
    response = client.post(
        "/api/v1/items",
        json={"name": "Test Item", "description": "Test Description"},
        headers=HEADERS,
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Test Item"
    assert data["description"] == "Test Description"
    assert "id" in data
    assert data["tenant_id"] == TENANT_ID


def test_create_duplicate_item() -> None:
    """Test creating duplicate item fails."""
    # Create first item
    client.post(
        "/api/v1/items",
        json={"name": "Duplicate Item", "description": "First"},
        headers=HEADERS,
    )

    # Try to create duplicate
    response = client.post(
        "/api/v1/items",
        json={"name": "Duplicate Item", "description": "Second"},
        headers=HEADERS,
    )
    assert response.status_code == 409  # Conflict
    assert "already exists" in response.json()["error"]


def test_list_items() -> None:
    """Test listing items with pagination."""
    # Create some items
    for i in range(5):
        client.post(
            "/api/v1/items",
            json={"name": f"Item {i}", "description": f"Description {i}"},
            headers=HEADERS,
        )

    # List items
    response = client.get("/api/v1/items", headers=HEADERS)
    assert response.status_code == 200
    data = response.json()
    assert "data" in data
    assert "total" in data
    assert len(data["data"]) >= 5
    assert data["total"] >= 5


def test_get_item_by_id() -> None:
    """Test getting item by ID."""
    # Create item
    create_response = client.post(
        "/api/v1/items",
        json={"name": "Get Test Item", "description": "Test"},
        headers=HEADERS,
    )
    item_id = create_response.json()["id"]

    # Get item
    response = client.get(f"/api/v1/items/{item_id}", headers=HEADERS)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == item_id
    assert data["name"] == "Get Test Item"


def test_get_nonexistent_item() -> None:
    """Test getting nonexistent item returns 404."""
    fake_id = str(uuid.uuid4())
    response = client.get(f"/api/v1/items/{fake_id}", headers=HEADERS)
    assert response.status_code == 404


def test_update_item() -> None:
    """Test updating an item."""
    # Create item
    create_response = client.post(
        "/api/v1/items",
        json={"name": "Update Test Item", "description": "Original"},
        headers=HEADERS,
    )
    item_id = create_response.json()["id"]

    # Update item
    response = client.patch(
        f"/api/v1/items/{item_id}",
        json={"name": "Updated Item", "description": "Updated Description"},
        headers=HEADERS,
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Updated Item"
    assert data["description"] == "Updated Description"


def test_delete_item() -> None:
    """Test deleting an item."""
    # Create item
    create_response = client.post(
        "/api/v1/items",
        json={"name": "Delete Test Item", "description": "To be deleted"},
        headers=HEADERS,
    )
    item_id = create_response.json()["id"]

    # Delete item
    response = client.delete(f"/api/v1/items/{item_id}", headers=HEADERS)
    assert response.status_code == 200

    # Verify deletion
    get_response = client.get(f"/api/v1/items/{item_id}", headers=HEADERS)
    assert get_response.status_code == 404


def test_tenant_isolation() -> None:
    """Test that items are isolated by tenant."""
    tenant1_id = str(uuid.uuid4())
    tenant2_id = str(uuid.uuid4())

    # Create item for tenant 1
    response1 = client.post(
        "/api/v1/items",
        json={"name": "Tenant 1 Item", "description": "Belongs to tenant 1"},
        headers={"X-Tenant-ID": tenant1_id},
    )
    assert response1.status_code == 201
    item_id = response1.json()["id"]

    # Try to access from tenant 2
    response2 = client.get(
        f"/api/v1/items/{item_id}",
        headers={"X-Tenant-ID": tenant2_id},
    )
    assert response2.status_code == 404  # Not found because different tenant


def test_missing_tenant_header() -> None:
    """Test that missing tenant header returns error."""
    response = client.get("/api/v1/items")
    assert response.status_code == 400
    assert "X-Tenant-ID" in response.json()["detail"]


def test_search_items() -> None:
    """Test searching items by name."""
    # Create items with different names
    client.post(
        "/api/v1/items",
        json={"name": "Searchable Item Alpha", "description": "Test"},
        headers=HEADERS,
    )
    client.post(
        "/api/v1/items",
        json={"name": "Searchable Item Beta", "description": "Test"},
        headers=HEADERS,
    )
    client.post(
        "/api/v1/items",
        json={"name": "Different Name", "description": "Test"},
        headers=HEADERS,
    )

    # Search for "Searchable"
    response = client.get("/api/v1/items/search?q=Searchable", headers=HEADERS)
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 2
    assert all("Searchable" in item["name"] for item in data)
