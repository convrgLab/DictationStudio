"""Search routes."""

from fastapi import APIRouter

router = APIRouter()


@router.get("")
async def search():
    """Global search."""
    return {"message": "Global search - TODO"}
