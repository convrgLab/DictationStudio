"""Transcript routes."""

import os
from typing import List
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Query
from sqlalchemy.orm import Session

from apps.api.db import get_db
from apps.api.models.transcript import Transcript
from apps.api.models.document import Document
from apps.api.schemas.transcript import TranscriptUploadOut
from apps.api.deps import get_api_key
from apps.api.config import settings

router = APIRouter()


@router.post("/upload", response_model=TranscriptUploadOut)
async def upload_transcript(
    file: UploadFile = File(...),
    document_id: str = Query(..., description="Document ID"),
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Upload an audio file for transcription."""
    # Verify document exists
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail={"error": {"code": "document_not_found", "message": "Document not found"}})
    
    # Validate file type
    if not file.content_type or not file.content_type.startswith('audio/'):
        raise HTTPException(status_code=400, detail={"error": {"code": "invalid_file_type", "message": "File must be an audio file"}})
    
    # Validate file size
    file_size = 0
    content = await file.read()
    file_size = len(content)
    max_size = settings.max_upload_mb * 1024 * 1024  # Convert MB to bytes
    
    if file_size > max_size:
        raise HTTPException(
            status_code=413, 
            detail={"error": {"code": "file_too_large", "message": f"File size exceeds {settings.max_upload_mb}MB limit"}}
        )
    
    # Generate unique filename
    file_id = str(uuid4())
    file_extension = os.path.splitext(file.filename)[1] if file.filename else '.wav'
    filename = f"{file_id}{file_extension}"
    
    # Ensure audio directory exists
    os.makedirs(settings.audio_dir, exist_ok=True)
    
    # Save file
    file_path = os.path.join(settings.audio_dir, filename)
    with open(file_path, "wb") as f:
        f.write(content)
    
    # Create transcript record
    transcript = Transcript(
        filename=filename,
        file_path=file_path,
        file_size=file_size,
        content_type=file.content_type,
        document_id=document_id,
        status="uploaded"
    )
    db.add(transcript)
    db.commit()
    db.refresh(transcript)
    
    return TranscriptUploadOut(
        transcript_id=transcript.id,
        filename=filename,
        file_size=file_size,
        status="uploaded",
        message="Audio file uploaded successfully. Transcription will start shortly."
    )


@router.get("/{transcript_id}")
async def get_transcript(
    transcript_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Get a transcript by ID."""
    transcript = db.query(Transcript).filter(Transcript.id == transcript_id).first()
    if not transcript:
        raise HTTPException(status_code=404, detail={"error": {"code": "transcript_not_found", "message": "Transcript not found"}})
    
    return {
        "id": transcript.id,
        "filename": transcript.filename,
        "file_size": transcript.file_size,
        "content_type": transcript.content_type,
        "status": transcript.status,
        "transcript_text": transcript.transcript_text,
        "confidence_score": transcript.confidence_score,
        "processing_time": transcript.processing_time,
        "created_at": transcript.created_at,
        "updated_at": transcript.updated_at
    }


@router.delete("/{transcript_id}", status_code=204)
async def delete_transcript(
    transcript_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Delete a transcript and its associated file."""
    transcript = db.query(Transcript).filter(Transcript.id == transcript_id).first()
    if not transcript:
        raise HTTPException(status_code=404, detail={"error": {"code": "transcript_not_found", "message": "Transcript not found"}})
    
    # Delete the file if it exists
    if os.path.exists(transcript.file_path):
        try:
            os.remove(transcript.file_path)
        except OSError:
            pass  # File might already be deleted
    
    # Delete the database record
    db.delete(transcript)
    db.commit()
    
    return None


@router.post("/{transcript_id}/transcribe")
async def start_transcription(
    transcript_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(get_api_key)
):
    """Start transcription process for an uploaded audio file."""
    transcript = db.query(Transcript).filter(Transcript.id == transcript_id).first()
    if not transcript:
        raise HTTPException(status_code=404, detail={"error": {"code": "transcript_not_found", "message": "Transcript not found"}})
    
    if transcript.status != "uploaded":
        raise HTTPException(status_code=400, detail={"error": {"code": "invalid_status", "message": "Transcript is not in uploaded status"}})
    
    # Update status to processing
    transcript.status = "processing"
    db.commit()
    
    # TODO: Implement actual transcription logic here
    # For now, we'll simulate the process
    transcript.transcript_text = "This is a placeholder transcription. Implement actual STT logic here."
    transcript.confidence_score = 0.95
    transcript.processing_time = 30.5
    transcript.status = "completed"
    db.commit()
    
    return {
        "transcript_id": transcript_id,
        "status": "completed",
        "message": "Transcription completed successfully"
    }
