"""Folder schemas."""

from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class FolderIn(BaseModel):
    """Folder input."""
    name: str = Field(..., min_length=1, max_length=255)


class FolderOut(BaseModel):
    """Folder output."""
    id: str
    project_id: str
    name: str
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class FolderUpdate(BaseModel):
    """Folder update."""
    name: Optional[str] = Field(None, min_length=1, max_length=255)