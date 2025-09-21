"""Version schemas."""

from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class VersionCreate(BaseModel):
    """Version creation."""
    note: Optional[str] = Field(None, max_length=500)


class VersionOut(BaseModel):
    """Version output."""
    id: str
    document_id: str
    note: Optional[str]
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class VersionDetail(BaseModel):
    """Version detail with content."""
    id: str
    document_id: str
    note: Optional[str]
    content: str
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)