"""Document routes."""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import or_, and_

from apps.api.deps import get_db, get_api_key
from apps.api.models.document import Document
from apps.api.models.project import Project
from apps.api.models.folder import Folder
from apps.api.models.tag import Tag
from apps.api.models.doc_tag import DocumentTag
from apps.api.schemas.document import DocumentIn, DocumentOut, DocumentUpdate
from apps.api.utils.pagination import PaginationParams, paginate

router = APIRouter()


def _compute_word_metrics(content: str) -> tuple[int, int]:
    """Compute word count and reading minutes."""
    words = content.split() if content else []
    word_count = len([word for word in words if word.strip()])
    reading_mins = max(1, word_count // 200) if word_count > 0 else 0  # 200 words per minute
    return word_count, reading_mins


def _get_document_tags(document: Document, db: Session) -> List[str]:
    """Get tag names for a document."""
    tag_names = db.query(Tag.name).join(DocumentTag).filter(
        DocumentTag.document_id == document.id
    ).all()
    return [tag[0] for tag in tag_names]


@router.get("", response_model=dict)
async def list_documents(
    project_id: Optional[str] = Query(None, description="Project ID"),
    folder_id: Optional[str] = Query(None, description="Folder ID"),
    q: Optional[str] = Query(None, description="Search query"),
    tags: Optional[str] = Query(None, description="Comma-separated tag names"),
    status: Optional[str] = Query(None, description="Document status"),
    pagination: PaginationParams = Depends(),
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """List documents with filters."""
    query = db.query(Document)
    
    # Apply filters
    if project_id:
        # Verify project exists
        project = db.query(Project).filter(Project.id == project_id).first()
        if not project:
            raise HTTPException(status_code=404, detail={"error": {"code": "project_not_found", "message": "Project not found"}})
        query = query.filter(Document.project_id == project_id)
    
    if folder_id:
        # Verify folder exists
        folder = db.query(Folder).filter(Folder.id == folder_id).first()
        if not folder:
            raise HTTPException(status_code=404, detail={"error": {"code": "folder_not_found", "message": "Folder not found"}})
        query = query.filter(Document.folder_id == folder_id)
    
    if q:
        # Search in title and content
        search_filter = or_(
            Document.name.ilike(f"%{q}%"),
            Document.content.ilike(f"%{q}%")
        )
        query = query.filter(search_filter)
    
    if status:
        query = query.filter(Document.status == status)
    
    if tags:
        # Filter by tags
        tag_list = [tag.strip() for tag in tags.split(",")]
        query = query.join(DocumentTag).join(Tag).filter(Tag.name.in_(tag_list))
    
    # Order by updated_at desc
    query = query.order_by(Document.updated_at.desc())
    
    # Apply pagination
    result = paginate(query, pagination)
    
    # Add tags to documents
    documents_with_tags = []
    for doc in result.items:
        doc_out = DocumentOut.model_validate(doc)
        doc_out.tags = _get_document_tags(doc, db)
        documents_with_tags.append(doc_out)
    
    return {
        "items": documents_with_tags,
        "total": result.total,
        "page": pagination.page,
        "size": pagination.size,
        "pages": result.pages
    }


@router.post("", response_model=DocumentOut, status_code=201)
async def create_document(
    document_in: DocumentIn,
    project_id: str = Query(..., description="Project ID"),
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Create a new document."""
    # Verify project exists
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail={"error": {"code": "project_not_found", "message": "Project not found"}})
    
    # Verify folder exists if provided
    if document_in.folder_id:
        folder = db.query(Folder).filter(Folder.id == document_in.folder_id).first()
        if not folder:
            raise HTTPException(status_code=404, detail={"error": {"code": "folder_not_found", "message": "Folder not found"}})
    
    # Check for duplicate name in project
    existing = db.query(Document).filter(
        Document.project_id == project_id,
        Document.name == document_in.name
    ).first()
    if existing:
        raise HTTPException(status_code=409, detail={"error": {"code": "document_exists", "message": "Document with this name already exists"}})
    
    # Compute metrics
    content = document_in.content or ""
    word_count, reading_mins = _compute_word_metrics(content)
    
    # Create document
    document = Document(
        name=document_in.name,
        content=content,
        language=document_in.language,
        status=document_in.status,
        project_id=project_id,
        folder_id=document_in.folder_id,
        word_count=word_count,
        reading_mins=reading_mins
    )
    db.add(document)
    db.flush()  # Get the ID
    
    # Add tags if provided
    if document_in.tags:
        for tag_name in document_in.tags:
            # Find or create tag in workspace
            tag = db.query(Tag).filter(
                Tag.workspace_id == project.workspace_id,
                Tag.name == tag_name
            ).first()
            
            if tag:
                # Add association
                doc_tag = DocumentTag(document_id=document.id, tag_id=tag.id)
                db.add(doc_tag)
    
    db.commit()
    db.refresh(document)
    
    # Create response with tags
    doc_out = DocumentOut.model_validate(document)
    doc_out.tags = _get_document_tags(document, db)
    
    return doc_out


@router.get("/{document_id}", response_model=DocumentOut)
async def get_document(
    document_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Get a document by ID."""
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail={"error": {"code": "document_not_found", "message": "Document not found"}})
    
    # Create response with tags
    doc_out = DocumentOut.model_validate(document)
    doc_out.tags = _get_document_tags(document, db)
    
    return doc_out


@router.patch("/{document_id}", response_model=DocumentOut)
async def update_document(
    document_id: str,
    document_update: DocumentUpdate,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Update a document."""
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail={"error": {"code": "document_not_found", "message": "Document not found"}})
    
    # Check for duplicate name in project if name is being updated
    if document_update.name and document_update.name != document.name:
        existing = db.query(Document).filter(
            Document.project_id == document.project_id,
            Document.name == document_update.name,
            Document.id != document_id
        ).first()
        if existing:
            raise HTTPException(status_code=409, detail={"error": {"code": "document_exists", "message": "Document with this name already exists"}})
    
    # Verify folder exists if being updated
    if document_update.folder_id:
        folder = db.query(Folder).filter(Folder.id == document_update.folder_id).first()
        if not folder:
            raise HTTPException(status_code=404, detail={"error": {"code": "folder_not_found", "message": "Folder not found"}})
    
    # Update fields
    if document_update.name is not None:
        document.name = document_update.name
    if document_update.content is not None:
        document.content = document_update.content
        # Recompute metrics
        word_count, reading_mins = _compute_word_metrics(document.content)
        document.word_count = word_count
        document.reading_mins = reading_mins
    if document_update.language is not None:
        document.language = document_update.language
    if document_update.status is not None:
        document.status = document_update.status
    if document_update.folder_id is not None:
        document.folder_id = document_update.folder_id
    
    # Update tags if provided
    if document_update.tags is not None:
        # Get project for workspace_id
        project = db.query(Project).filter(Project.id == document.project_id).first()
        
        # Remove existing tags
        db.query(DocumentTag).filter(DocumentTag.document_id == document_id).delete()
        
        # Add new tags
        for tag_name in document_update.tags:
            # Find tag in workspace
            tag = db.query(Tag).filter(
                Tag.workspace_id == project.workspace_id,
                Tag.name == tag_name
            ).first()
            
            if tag:
                # Add association
                doc_tag = DocumentTag(document_id=document.id, tag_id=tag.id)
                db.add(doc_tag)
    
    db.commit()
    db.refresh(document)
    
    # Create response with tags
    doc_out = DocumentOut.model_validate(document)
    doc_out.tags = _get_document_tags(document, db)
    
    return doc_out


@router.delete("/{document_id}", status_code=204)
async def delete_document(
    document_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Delete a document."""
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail={"error": {"code": "document_not_found", "message": "Document not found"}})
    
    # Note: Associated versions, tags, and shares will be deleted via cascade
    db.delete(document)
    db.commit()
    
    return None


@router.post("/{document_id}/duplicate", response_model=DocumentOut, status_code=201)
async def duplicate_document(
    document_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Duplicate a document."""
    original = db.query(Document).filter(Document.id == document_id).first()
    if not original:
        raise HTTPException(status_code=404, detail={"error": {"code": "document_not_found", "message": "Document not found"}})
    
    # Create duplicate
    duplicate = Document(
        name=f"{original.name} (Copy)",
        content=original.content,
        language=original.language,
        status=original.status,
        project_id=original.project_id,
        folder_id=original.folder_id,
        word_count=original.word_count,
        reading_mins=original.reading_mins
    )
    db.add(duplicate)
    db.flush()  # Get the ID
    
    # Copy tags
    original_tags = db.query(DocumentTag).filter(DocumentTag.document_id == document_id).all()
    for doc_tag in original_tags:
        new_doc_tag = DocumentTag(document_id=duplicate.id, tag_id=doc_tag.tag_id)
        db.add(new_doc_tag)
    
    db.commit()
    db.refresh(duplicate)
    
    # Create response with tags
    doc_out = DocumentOut.model_validate(duplicate)
    doc_out.tags = _get_document_tags(duplicate, db)
    
    return doc_out


@router.post("/{document_id}/tags", response_model=DocumentOut)
async def update_document_tags(
    document_id: str,
    tag_names: List[str],
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Update document tags by tag names."""
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail={"error": {"code": "document_not_found", "message": "Document not found"}})
    
    # Get project for workspace_id
    project = db.query(Project).filter(Project.id == document.project_id).first()
    
    # Remove existing tags
    db.query(DocumentTag).filter(DocumentTag.document_id == document_id).delete()
    
    # Add new tags
    for tag_name in tag_names:
        # Find tag in workspace
        tag = db.query(Tag).filter(
            Tag.workspace_id == project.workspace_id,
            Tag.name == tag_name
        ).first()
        
        if tag:
            # Add association
            doc_tag = DocumentTag(document_id=document.id, tag_id=tag.id)
            db.add(doc_tag)
    
    db.commit()
    
    # Create response with tags
    doc_out = DocumentOut.model_validate(document)
    doc_out.tags = _get_document_tags(document, db)
    
    return doc_out