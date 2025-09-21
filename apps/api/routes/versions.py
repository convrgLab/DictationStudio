"""Version routes."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from apps.api.deps import get_db, get_api_key
from apps.api.models.version import Version
from apps.api.models.document import Document
from apps.api.schemas.version import VersionCreate, VersionOut, VersionDetail
from apps.api.schemas.document import DocumentOut

router = APIRouter()


@router.get("/documents/{document_id}/versions", response_model=List[VersionOut])
async def list_versions(
    document_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """List versions for a document."""
    # Verify document exists
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail={"error": {"code": "document_not_found", "message": "Document not found"}})
    
    # Get versions (most recent first)
    versions = db.query(Version).filter(Version.document_id == document_id).order_by(Version.created_at.desc()).all()
    return [VersionOut.model_validate(version) for version in versions]


@router.post("/documents/{document_id}/versions", response_model=VersionOut, status_code=201)
async def create_version(
    document_id: str,
    version_create: VersionCreate,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Create a version snapshot of a document."""
    # Verify document exists
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail={"error": {"code": "document_not_found", "message": "Document not found"}})
    
    # Create version with current document content
    version = Version(
        document_id=document_id,
        note=version_create.note,
        content=document.content  # Snapshot current content
    )
    db.add(version)
    db.commit()
    db.refresh(version)
    
    return VersionOut.model_validate(version)


@router.get("/versions/{version_id}", response_model=VersionDetail)
async def get_version(
    version_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Get a version with full content."""
    version = db.query(Version).filter(Version.id == version_id).first()
    if not version:
        raise HTTPException(status_code=404, detail={"error": {"code": "version_not_found", "message": "Version not found"}})
    
    return VersionDetail.model_validate(version)


@router.post("/versions/{version_id}/restore", response_model=DocumentOut)
async def restore_version(
    version_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Restore a document to a previous version."""
    version = db.query(Version).filter(Version.id == version_id).first()
    if not version:
        raise HTTPException(status_code=404, detail={"error": {"code": "version_not_found", "message": "Version not found"}})
    
    # Get the document
    document = db.query(Document).filter(Document.id == version.document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail={"error": {"code": "document_not_found", "message": "Document not found"}})
    
    # Restore content from version
    document.content = version.content
    
    # Recompute word count and reading time
    words = document.content.split() if document.content else []
    document.word_count = len([word for word in words if word.strip()])
    document.reading_mins = max(1, document.word_count // 200)  # 200 words per minute
    
    db.commit()
    db.refresh(document)
    
    return DocumentOut.model_validate(document)