"""Transcript schemas."""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any


class TranscriptSegment(BaseModel):
    """Transcript segment."""
    t0: float
    t1: float
    text: str


class TranscriptUploadOut(BaseModel):
    """Transcript upload output."""
    id: str
    project_id: Optional[str]
    folder_id: Optional[str]
    title: str
    language: str
    engine: str
    segments: List[TranscriptSegment]
    audio_path: str
    created_at: str
    
    class Config:
        from_attributes = True


class TranscriptOut(BaseModel):
    """Transcript output."""
    id: str
    project_id: str
    folder_id: Optional[str]
    title: str
    language: str
    audio_path: str
    engine: str
    segments: List[TranscriptSegment]
    created_at: str
    
    class Config:
        from_attributes = True


class TranscriptUpload(BaseModel):
    """Transcript upload input."""
    project_id: Optional[str] = None
    folder_id: Optional[str] = None
    title: Optional[str] = None
    language: str = Field(default="en", pattern=r'^[a-z]{2}(-[A-Z]{2})?$')
