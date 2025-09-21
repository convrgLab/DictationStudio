"""Import/Export routes."""

from fastapi import APIRouter

router = APIRouter()


@router.post("/markdown")
async def import_markdown():
    """Import markdown."""
    return {"message": "Import markdown - TODO"}


@router.get("/export/{doc_id}.md")
async def export_markdown(doc_id: str):
    """Export markdown."""
    return {"message": f"Export markdown for doc {doc_id} - TODO"}


@router.get("/export/{doc_id}.pdf")
async def export_pdf(doc_id: str):
    """Export PDF."""
    return {"message": f"Export PDF for doc {doc_id} - TODO"}


@router.get("/backup/export")
async def export_backup():
    """Export backup."""
    return {"message": "Export backup - TODO"}
