"""Tag schemas."""

from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class TagIn(BaseModel):
    """Tag input."""
    name: str = Field(..., min_length=1, max_length=255)
    color: Optional[str] = Field(None, pattern=r'^#[0-9A-Fa-f]{6}$')


class TagOut(BaseModel):
    """Tag output."""
    id: str
    workspace_id: str
    name: str
    color: Optional[str]
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class TagUpdate(BaseModel):
    """Tag update."""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    color: Optional[str] = Field(None, pattern=r'^#[0-9A-Fa-f]{6}$')