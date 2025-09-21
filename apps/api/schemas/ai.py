"""AI schemas."""

from pydantic import BaseModel, Field
from typing import Optional, List, Literal


class RefineIn(BaseModel):
    """Refine input."""
    text: str
    tone: Literal["neutral", "formal", "casual", "blog", "academic"] = "neutral"


class RefineOut(BaseModel):
    """Refine output."""
    text: str


class SummarizeIn(BaseModel):
    """Summarize input."""
    text: str
    words: Optional[int] = Field(None, ge=10, le=500)


class SummarizeOut(BaseModel):
    """Summarize output."""
    summary: str


class TranslateIn(BaseModel):
    """Translate input."""
    text: str
    to: Literal["en", "de", "fr"]


class TranslateOut(BaseModel):
    """Translate output."""
    text: str


class ExtractTagsIn(BaseModel):
    """Extract tags input."""
    text: str


class ExtractTagsOut(BaseModel):
    """Extract tags output."""
    tags: List[str]


class ChatMessage(BaseModel):
    """Chat message."""
    role: Literal["system", "user", "assistant"]
    content: str


class ChatContext(BaseModel):
    """Chat context."""
    doc_id: Optional[str] = None
    project_id: Optional[str] = None
    selection: Optional[str] = None


class ChatIn(BaseModel):
    """Chat input."""
    messages: List[ChatMessage]
    context: Optional[ChatContext] = None


class ChatOut(BaseModel):
    """Chat output."""
    reply: str
    citations: Optional[List[str]] = None
