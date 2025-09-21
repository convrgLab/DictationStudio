"""Folder routes."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from apps.api.deps import get_db, get_api_key
from apps.api.models.folder import Folder
from apps.api.models.project import Project
from apps.api.schemas.folder import FolderIn, FolderOut, FolderUpdate

router = APIRouter()


@router.get("/projects/{project_id}/folders", response_model=List[FolderOut])
async def list_folders(
    project_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """List folders in a project."""
    # Verify project exists
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail={"error": {"code": "project_not_found", "message": "Project not found"}})
    
    # Get folders
    folders = db.query(Folder).filter(Folder.project_id == project_id).order_by(Folder.updated_at.desc()).all()
    return [FolderOut.model_validate(folder) for folder in folders]


@router.post("/projects/{project_id}/folders", response_model=FolderOut, status_code=201)
async def create_folder(
    project_id: str,
    folder_in: FolderIn,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Create a folder in a project."""
    # Verify project exists
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail={"error": {"code": "project_not_found", "message": "Project not found"}})
    
    # Check for duplicate name in project
    existing = db.query(Folder).filter(
        Folder.project_id == project_id,
        Folder.name == folder_in.name
    ).first()
    if existing:
        raise HTTPException(status_code=409, detail={"error": {"code": "folder_exists", "message": "Folder with this name already exists"}})
    
    # Create folder
    folder = Folder(
        name=folder_in.name,
        project_id=project_id
    )
    db.add(folder)
    db.commit()
    db.refresh(folder)
    
    return FolderOut.model_validate(folder)


@router.get("/folders/{folder_id}", response_model=FolderOut)
async def get_folder(
    folder_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Get a folder by ID."""
    folder = db.query(Folder).filter(Folder.id == folder_id).first()
    if not folder:
        raise HTTPException(status_code=404, detail={"error": {"code": "folder_not_found", "message": "Folder not found"}})
    
    return FolderOut.model_validate(folder)


@router.patch("/folders/{folder_id}", response_model=FolderOut)
async def update_folder(
    folder_id: str,
    folder_update: FolderUpdate,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Update a folder."""
    folder = db.query(Folder).filter(Folder.id == folder_id).first()
    if not folder:
        raise HTTPException(status_code=404, detail={"error": {"code": "folder_not_found", "message": "Folder not found"}})
    
    # Check for duplicate name if name is being updated
    if folder_update.name and folder_update.name != folder.name:
        existing = db.query(Folder).filter(
            Folder.project_id == folder.project_id,
            Folder.name == folder_update.name,
            Folder.id != folder_id
        ).first()
        if existing:
            raise HTTPException(status_code=409, detail={"error": {"code": "folder_exists", "message": "Folder with this name already exists"}})
    
    # Update folder
    if folder_update.name is not None:
        folder.name = folder_update.name
    
    db.commit()
    db.refresh(folder)
    
    return FolderOut.model_validate(folder)


@router.delete("/folders/{folder_id}", status_code=204)
async def delete_folder(
    folder_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Delete a folder."""
    folder = db.query(Folder).filter(Folder.id == folder_id).first()
    if not folder:
        raise HTTPException(status_code=404, detail={"error": {"code": "folder_not_found", "message": "Folder not found"}})
    
    # Note: Documents in this folder will have folder_id set to NULL due to cascade rules
    db.delete(folder)
    db.commit()
    
    return None