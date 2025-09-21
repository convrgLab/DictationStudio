"""Project routes."""

from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from apps.api.db import get_db
from apps.api.models.project import Project
from apps.api.models.workspace import Workspace
from apps.api.schemas.project import ProjectIn, ProjectOut
from apps.api.utils.pagination import PaginationParams, paginate
from apps.api.deps import get_api_key

router = APIRouter()


@router.get("", response_model=dict)
async def list_projects(
    workspace_id: str = Query(..., description="Workspace ID"),
    pagination: PaginationParams = Depends(),
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """List projects in a workspace."""
    # Verify workspace exists
    workspace = db.query(Workspace).filter(Workspace.id == workspace_id).first()
    if not workspace:
        raise HTTPException(status_code=404, detail={"error": {"code": "workspace_not_found", "message": "Workspace not found"}})
    
    # Query projects
    query = db.query(Project).filter(Project.workspace_id == workspace_id)
    
    # Apply pagination
    result = paginate(query, pagination)
    
    return {
        "items": [ProjectOut.model_validate(project) for project in result.items],
        "total": result.total,
        "page": pagination.page,
        "size": pagination.size,
        "pages": result.pages
    }


@router.post("", response_model=ProjectOut, status_code=201)
async def create_project(
    project_in: ProjectIn,
    workspace_id: str = Query(..., description="Workspace ID"),
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Create a new project."""
    # Verify workspace exists
    workspace = db.query(Workspace).filter(Workspace.id == workspace_id).first()
    if not workspace:
        raise HTTPException(status_code=404, detail={"error": {"code": "workspace_not_found", "message": "Workspace not found"}})
    
    # Check for duplicate name in workspace
    existing = db.query(Project).filter(
        Project.workspace_id == workspace_id,
        Project.name == project_in.name
    ).first()
    if existing:
        raise HTTPException(status_code=409, detail={"error": {"code": "project_exists", "message": "Project with this name already exists"}})
    
    # Create project
    project = Project(
        name=project_in.name,
        description=project_in.description,
        workspace_id=workspace_id
    )
    db.add(project)
    db.commit()
    db.refresh(project)
    
    return ProjectOut.model_validate(project)


@router.get("/{project_id}", response_model=ProjectOut)
async def get_project(
    project_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Get a project by ID."""
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail={"error": {"code": "project_not_found", "message": "Project not found"}})
    
    return ProjectOut.model_validate(project)


@router.patch("/{project_id}", response_model=ProjectOut)
async def update_project(
    project_id: str,
    project_in: ProjectIn,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Update a project."""
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail={"error": {"code": "project_not_found", "message": "Project not found"}})
    
    # Check for duplicate name in workspace
    if project_in.name != project.name:
        existing = db.query(Project).filter(
            Project.workspace_id == project.workspace_id,
            Project.name == project_in.name,
            Project.id != project_id
        ).first()
        if existing:
            raise HTTPException(status_code=409, detail={"error": {"code": "project_exists", "message": "Project with this name already exists"}})
    
    # Update project
    project.name = project_in.name
    project.description = project_in.description
    db.commit()
    db.refresh(project)
    
    return ProjectOut.model_validate(project)


@router.delete("/{project_id}", status_code=204)
async def delete_project(
    project_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Delete a project."""
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail={"error": {"code": "project_not_found", "message": "Project not found"}})
    
    db.delete(project)
    db.commit()
    
    return None


@router.get("/{project_id}/stats")
async def get_project_stats(
    project_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Get project statistics."""
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail={"error": {"code": "project_not_found", "message": "Project not found"}})
    
    # Count documents and folders
    from apps.api.models.document import Document
    from apps.api.models.folder import Folder
    
    document_count = db.query(Document).filter(Document.project_id == project_id).count()
    folder_count = db.query(Folder).filter(Folder.project_id == project_id).count()
    
    return {
        "project_id": project_id,
        "document_count": document_count,
        "folder_count": folder_count,
        "created_at": project.created_at,
        "updated_at": project.updated_at
    }
