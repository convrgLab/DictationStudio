"""Share schemas."""

from pydantic import BaseModel


class ShareEnableOut(BaseModel):
    """Share enable output."""
    slug: str
    enabled: bool
    url: str


class ShareToggle(BaseModel):
    """Share toggle input."""
    enabled: bool
