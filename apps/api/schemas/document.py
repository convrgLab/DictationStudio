"""Document schemas."""

from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List
from enum import Enum


class DocumentStatus(str, Enum):
    """Document status."""
    DRAFT = "draft"
    PUBLISHED = "published"


class DocumentIn(BaseModel):
    """Document input."""
    name: str = Field(..., min_length=1, max_length=500)
    content: Optional[str] = Field(None)
    folder_id: Optional[str] = None
    language: str = Field(default="en", pattern=r'^[a-z]{2}(-[A-Z]{2})?$')
    status: DocumentStatus = DocumentStatus.DRAFT
    tags: Optional[List[str]] = []


class DocumentUpdate(BaseModel):
    """Document update."""
    name: Optional[str] = Field(None, min_length=1, max_length=500)
    content: Optional[str] = None
    language: Optional[str] = Field(None, pattern=r'^[a-z]{2}(-[A-Z]{2})?$')
    status: Optional[DocumentStatus] = None
    folder_id: Optional[str] = None
    tags: Optional[List[str]] = None


class DocumentOut(BaseModel):
    """Document output."""
    id: str
    project_id: str
    folder_id: Optional[str]
    name: str
    content: str
    language: str
    status: DocumentStatus
    word_count: int
    reading_mins: int
    tags: List[str] = []
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class DocumentFilters(BaseModel):
    """Document filters for listing."""
    q: Optional[str] = None
    project_id: Optional[str] = None
    folder_id: Optional[str] = None
    tags: Optional[List[str]] = None
    status: Optional[DocumentStatus] = None
    date_from: Optional[str] = None
    date_to: Optional[str] = None
    page: int = Field(default=1, ge=1)
    size: int = Field(default=20, ge=1, le=100)