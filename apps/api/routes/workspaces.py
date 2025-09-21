"""Workspace routes."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from apps.api.db import get_db
from apps.api.deps import AuthDep, PaginationDep
from apps.api.schemas.workspace import WorkspaceIn, WorkspaceOut, WorkspaceUpdate
from apps.api.schemas.common import Page
from apps.api.models.workspace import Workspace
from apps.api.utils.pagination import PaginatedResponse, PaginationParams

router = APIRouter()


@router.get("", response_model=Page[WorkspaceOut])
async def list_workspaces(
    db: Session = Depends(get_db),
    auth: str = AuthDep,
    pagination: PaginationParams = PaginationDep
):
    """List workspaces."""
    # Get total count
    total = db.query(Workspace).count()
    
    # Get paginated results
    workspaces = db.query(Workspace)\
        .offset(pagination.offset)\
        .limit(pagination.size)\
        .all()
    
    return Page(
        items=workspaces,
        total=total,
        page=pagination.page,
        size=pagination.size
    )


@router.post("", response_model=WorkspaceOut, status_code=status.HTTP_201_CREATED)
async def create_workspace(
    workspace_in: WorkspaceIn,
    db: Session = Depends(get_db),
    auth: str = AuthDep
):
    """Create a new workspace."""
    # Check if workspace with same name exists
    existing = db.query(Workspace).filter(Workspace.name == workspace_in.name).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={
                "error": {
                    "code": "workspace_exists",
                    "message": f"Workspace '{workspace_in.name}' already exists"
                }
            }
        )
    
    workspace = Workspace(name=workspace_in.name)
    db.add(workspace)
    db.commit()
    db.refresh(workspace)
    
    return workspace


@router.get("/{workspace_id}", response_model=WorkspaceOut)
async def get_workspace(
    workspace_id: str,
    db: Session = Depends(get_db),
    auth: str = AuthDep
):
    """Get workspace by ID."""
    workspace = db.query(Workspace).filter(Workspace.id == workspace_id).first()
    if not workspace:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": {
                    "code": "workspace_not_found",
                    "message": "Workspace not found"
                }
            }
        )
    
    return workspace


@router.patch("/{workspace_id}", response_model=WorkspaceOut)
async def update_workspace(
    workspace_id: str,
    workspace_update: WorkspaceUpdate,
    db: Session = Depends(get_db),
    auth: str = AuthDep
):
    """Update workspace."""
    workspace = db.query(Workspace).filter(Workspace.id == workspace_id).first()
    if not workspace:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": {
                    "code": "workspace_not_found",
                    "message": "Workspace not found"
                }
            }
        )
    
    # Check if new name conflicts
    if workspace_update.name and workspace_update.name != workspace.name:
        existing = db.query(Workspace).filter(Workspace.name == workspace_update.name).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail={
                    "error": {
                        "code": "workspace_exists",
                        "message": f"Workspace '{workspace_update.name}' already exists"
                    }
                }
            )
    
    # Update fields
    if workspace_update.name is not None:
        workspace.name = workspace_update.name
    
    db.commit()
    db.refresh(workspace)
    
    return workspace


@router.delete("/{workspace_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_workspace(
    workspace_id: str,
    db: Session = Depends(get_db),
    auth: str = AuthDep
):
    """Delete workspace."""
    workspace = db.query(Workspace).filter(Workspace.id == workspace_id).first()
    if not workspace:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": {
                    "code": "workspace_not_found",
                    "message": "Workspace not found"
                }
            }
        )
    
    db.delete(workspace)
    db.commit()
