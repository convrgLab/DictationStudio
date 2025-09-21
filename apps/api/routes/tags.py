"""Tag routes."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from apps.api.deps import get_db, get_api_key
from apps.api.models.tag import Tag
from apps.api.models.workspace import Workspace
from apps.api.schemas.tag import TagIn, TagOut, TagUpdate

router = APIRouter()


@router.get("/workspaces/{workspace_id}/tags", response_model=List[TagOut])
async def list_tags(
    workspace_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """List tags in a workspace."""
    # Verify workspace exists
    workspace = db.query(Workspace).filter(Workspace.id == workspace_id).first()
    if not workspace:
        raise HTTPException(status_code=404, detail={"error": {"code": "workspace_not_found", "message": "Workspace not found"}})
    
    # Get tags
    tags = db.query(Tag).filter(Tag.workspace_id == workspace_id).order_by(Tag.name).all()
    return [TagOut.model_validate(tag) for tag in tags]


@router.post("/workspaces/{workspace_id}/tags", response_model=TagOut, status_code=201)
async def create_tag(
    workspace_id: str,
    tag_in: TagIn,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Create a tag in a workspace."""
    # Verify workspace exists
    workspace = db.query(Workspace).filter(Workspace.id == workspace_id).first()
    if not workspace:
        raise HTTPException(status_code=404, detail={"error": {"code": "workspace_not_found", "message": "Workspace not found"}})
    
    # Check for duplicate name in workspace (case-insensitive)
    existing = db.query(Tag).filter(
        Tag.workspace_id == workspace_id,
        Tag.name.ilike(tag_in.name)
    ).first()
    if existing:
        raise HTTPException(status_code=409, detail={"error": {"code": "tag_exists", "message": "Tag with this name already exists"}})
    
    # Create tag
    tag = Tag(
        name=tag_in.name,
        color=tag_in.color,
        workspace_id=workspace_id
    )
    db.add(tag)
    db.commit()
    db.refresh(tag)
    
    return TagOut.model_validate(tag)


@router.get("/tags/{tag_id}", response_model=TagOut)
async def get_tag(
    tag_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Get a tag by ID."""
    tag = db.query(Tag).filter(Tag.id == tag_id).first()
    if not tag:
        raise HTTPException(status_code=404, detail={"error": {"code": "tag_not_found", "message": "Tag not found"}})
    
    return TagOut.model_validate(tag)


@router.patch("/tags/{tag_id}", response_model=TagOut)
async def update_tag(
    tag_id: str,
    tag_update: TagUpdate,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Update a tag."""
    tag = db.query(Tag).filter(Tag.id == tag_id).first()
    if not tag:
        raise HTTPException(status_code=404, detail={"error": {"code": "tag_not_found", "message": "Tag not found"}})
    
    # Check for duplicate name if name is being updated (case-insensitive)
    if tag_update.name and tag_update.name.lower() != tag.name.lower():
        existing = db.query(Tag).filter(
            Tag.workspace_id == tag.workspace_id,
            Tag.name.ilike(tag_update.name),
            Tag.id != tag_id
        ).first()
        if existing:
            raise HTTPException(status_code=409, detail={"error": {"code": "tag_exists", "message": "Tag with this name already exists"}})
    
    # Update tag
    if tag_update.name is not None:
        tag.name = tag_update.name
    if tag_update.color is not None:
        tag.color = tag_update.color
    
    db.commit()
    db.refresh(tag)
    
    return TagOut.model_validate(tag)


@router.delete("/tags/{tag_id}", status_code=204)
async def delete_tag(
    tag_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Delete a tag."""
    tag = db.query(Tag).filter(Tag.id == tag_id).first()
    if not tag:
        raise HTTPException(status_code=404, detail={"error": {"code": "tag_not_found", "message": "Tag not found"}})
    
    # Note: Document-tag associations will be deleted via cascade
    db.delete(tag)
    db.commit()
    
    return None