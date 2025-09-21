"""Workspace schemas."""

from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class WorkspaceIn(BaseModel):
    """Workspace input."""
    name: str = Field(..., min_length=1, max_length=255)


class WorkspaceOut(BaseModel):
    """Workspace output."""
    id: str
    name: str
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class WorkspaceUpdate(BaseModel):
    """Workspace update."""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
