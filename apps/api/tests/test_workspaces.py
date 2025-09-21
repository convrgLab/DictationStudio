"""Test workspace endpoints."""

import pytest


def test_list_workspaces_empty(client_with_auth):
    """Test listing workspaces when none exist."""
    response = client_with_auth.get("/workspaces")
    
    assert response.status_code == 200
    data = response.json()
    
    assert "items" in data
    assert "total" in data
    assert "page" in data
    assert "size" in data
    
    assert data["items"] == []
    assert data["total"] == 0


def test_create_workspace(client_with_auth):
    """Test creating a workspace."""
    workspace_data = {"name": "Test Workspace"}
    
    response = client_with_auth.post("/workspaces", json=workspace_data)
    
    assert response.status_code == 201
    data = response.json()
    
    assert "id" in data
    assert data["name"] == "Test Workspace"
    assert "created_at" in data


def test_create_workspace_duplicate_name(client_with_auth):
    """Test creating a workspace with duplicate name."""
    workspace_data = {"name": "Test Workspace"}
    
    # Create first workspace
    client_with_auth.post("/workspaces", json=workspace_data)
    
    # Try to create second workspace with same name
    response = client_with_auth.post("/workspaces", json=workspace_data)
    
    assert response.status_code == 409
    data = response.json()
    assert "detail" in data
    assert "error" in data["detail"]
    assert data["detail"]["error"]["code"] == "workspace_exists"


def test_get_workspace(client_with_auth):
    """Test getting a workspace by ID."""
    # Create workspace
    workspace_data = {"name": "Test Workspace"}
    create_response = client_with_auth.post("/workspaces", json=workspace_data)
    workspace_id = create_response.json()["id"]
    
    # Get workspace
    response = client_with_auth.get(f"/workspaces/{workspace_id}")
    
    assert response.status_code == 200
    data = response.json()
    
    assert data["id"] == workspace_id
    assert data["name"] == "Test Workspace"


def test_get_workspace_not_found(client_with_auth):
    """Test getting a non-existent workspace."""
    response = client_with_auth.get("/workspaces/non-existent-id")
    
    assert response.status_code == 404
    data = response.json()
    assert "detail" in data
    assert "error" in data["detail"]
    assert data["detail"]["error"]["code"] == "workspace_not_found"


def test_update_workspace(client_with_auth):
    """Test updating a workspace."""
    # Create workspace
    workspace_data = {"name": "Test Workspace"}
    create_response = client_with_auth.post("/workspaces", json=workspace_data)
    workspace_id = create_response.json()["id"]
    
    # Update workspace
    update_data = {"name": "Updated Workspace"}
    response = client_with_auth.patch(f"/workspaces/{workspace_id}", json=update_data)
    
    assert response.status_code == 200
    data = response.json()
    
    assert data["name"] == "Updated Workspace"


def test_delete_workspace(client_with_auth):
    """Test deleting a workspace."""
    # Create workspace
    workspace_data = {"name": "Test Workspace"}
    create_response = client_with_auth.post("/workspaces", json=workspace_data)
    workspace_id = create_response.json()["id"]
    
    # Delete workspace
    response = client_with_auth.delete(f"/workspaces/{workspace_id}")
    
    assert response.status_code == 204
    
    # Verify workspace is deleted
    get_response = client_with_auth.get(f"/workspaces/{workspace_id}")
    assert get_response.status_code == 404


def test_list_workspaces_with_pagination(client_with_auth):
    """Test listing workspaces with pagination."""
    # Create multiple workspaces
    for i in range(5):
        workspace_data = {"name": f"Workspace {i}"}
        client_with_auth.post("/workspaces", json=workspace_data)
    
    # Test pagination
    response = client_with_auth.get("/workspaces?page=1&size=3")
    
    assert response.status_code == 200
    data = response.json()
    
    assert len(data["items"]) == 3
    assert data["total"] == 5
    assert data["page"] == 1
    assert data["size"] == 3
