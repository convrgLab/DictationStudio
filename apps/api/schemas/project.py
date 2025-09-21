"""Project schemas."""

from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class ProjectIn(BaseModel):
    """Project input."""
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    color: Optional[str] = Field(None, pattern=r'^#[0-9A-Fa-f]{6}$')


class ProjectOut(BaseModel):
    """Project output."""
    id: str
    workspace_id: str
    name: str
    description: Optional[str]
    color: Optional[str]
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class ProjectUpdate(BaseModel):
    """Project update."""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    color: Optional[str] = Field(None, pattern=r'^#[0-9A-Fa-f]{6}$')


class ProjectStats(BaseModel):
    """Project statistics."""
    documents: int
    words: int
    updated_at: str
