"""Health check routes."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from apps.api.db import get_db
from apps.api.schemas.common import HealthResponse
from apps.api.config import settings

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def health_check(db: Session = Depends(get_db)):
    """Health check endpoint."""
    # Check database connection
    db_healthy = True
    try:
        from sqlalchemy import text
        db.execute(text("SELECT 1"))
    except Exception:
        db_healthy = False
    
    # Check Ollama (basic connectivity)
    ollama_healthy = False
    try:
        import httpx
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{settings.ollama_url}/api/tags", timeout=2.0)
            if response.status_code == 200:
                # Check if our model is available
                data = response.json()
                models = [model["name"] for model in data.get("models", [])]
                ollama_healthy = settings.llm_model in models
    except Exception:
        ollama_healthy = False
    
    return HealthResponse(
        status="ok",
        db=db_healthy,
        stt_backend=settings.stt_backend,
        ollama=ollama_healthy
    )
