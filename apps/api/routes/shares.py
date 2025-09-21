"""Share routes."""

from fastapi import APIRouter

router = APIRouter()


@router.post("/documents/{document_id}/share")
async def enable_share(document_id: str):
    """Enable share."""
    return {"message": f"Enable share for document {document_id} - TODO"}


@router.patch("/{slug}/toggle")
async def toggle_share(slug: str):
    """Toggle share."""
    return {"message": f"Toggle share {slug} - TODO"}


@router.get("/share/{slug}")
async def get_shared_document(slug: str):
    """Get shared document."""
    return {"message": f"Get shared document {slug} - TODO"}
