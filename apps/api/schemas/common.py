"""Common schemas."""

from typing import Generic, TypeVar, Dict, Any
from pydantic import BaseModel

T = TypeVar('T')


class Page(BaseModel, Generic[T]):
    """Paginated response."""
    items: list[T]
    total: int
    page: int
    size: int


class ErrorDTO(BaseModel):
    """Error response."""
    error: Dict[str, Any]


class HealthResponse(BaseModel):
    """Health check response."""
    status: str
    db: bool
    stt_backend: str
    ollama: bool
