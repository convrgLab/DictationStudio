"""Main FastAPI application."""

import time
from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import ORJSONResponse

from apps.api.config import settings
from apps.api.utils.logging import configure_logging, get_logger, generate_request_id, log_request
from apps.api.utils.rate_limit import rate_limiter
from apps.api.utils.files import ensure_dir


# Configure logging
configure_logging()
logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Application lifespan events."""
    # Startup
    logger.info("Starting Dictation Studio API")
    
    # Ensure storage directories exist
    ensure_dir(settings.storage_dir)
    ensure_dir(settings.audio_dir)
    ensure_dir(settings.doc_export_dir)
    
    logger.info("Storage directories created")
    
    yield
    
    # Shutdown
    logger.info("Shutting down Dictation Studio API")


# Create FastAPI app
app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Local-first dictation and document management API",
    default_response_class=ORJSONResponse,
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS"],
    allow_headers=["*"],
)


@app.middleware("http")
async def logging_middleware(request: Request, call_next):
    """Logging middleware."""
    request_id = generate_request_id()
    
    # Add request ID to request state
    request.state.request_id = request_id
    
    # Start timer
    start_time = time.time()
    
    # Process request
    response = await call_next(request)
    
    # Calculate duration
    duration_ms = (time.time() - start_time) * 1000
    
    # Log request
    log_request(
        logger,
        request_id,
        request.method,
        str(request.url.path),
        response.status_code,
        duration_ms,
        request.client.host if request.client else "unknown"
    )
    
    # Add request ID to response headers
    response.headers["X-Request-ID"] = request_id
    
    return response


@app.middleware("http")
async def rate_limit_middleware(request: Request, call_next):
    """Rate limiting middleware."""
    # Skip rate limiting for health check and docs
    if request.url.path in ["/health", "/docs", "/redoc", "/openapi.json"]:
        return await call_next(request)
    
    # Get client IP
    client_ip = request.client.host if request.client else "unknown"
    
    # Check rate limit
    is_allowed, retry_after = rate_limiter.is_allowed(client_ip)
    
    if not is_allowed:
        response = ORJSONResponse(
            status_code=429,
            content={
                "error": {
                    "code": "rate_limited",
                    "message": "Too many requests"
                }
            }
        )
        response.headers["Retry-After"] = str(int(retry_after))
        return response
    
    return await call_next(request)


# Import all models to ensure relationships are properly configured
from apps.api.models import (
    workspace, project, folder, document, version, tag, doc_tag, 
    transcript, share, chat
)

# Import and include routers
from apps.api.routes import health, workspaces, projects, folders, tags, documents, versions, transcripts, ai, shares, search, import_export

app.include_router(health.router, tags=["Health"])
app.include_router(workspaces.router, prefix="/workspaces", tags=["Workspaces"])
app.include_router(projects.router, prefix="/projects", tags=["Projects"])
app.include_router(folders.router, prefix="/folders", tags=["Folders"])
app.include_router(tags.router, prefix="/tags", tags=["Tags"])
app.include_router(documents.router, prefix="/documents", tags=["Documents"])
app.include_router(versions.router, prefix="/versions", tags=["Versions"])
app.include_router(transcripts.router, prefix="/transcripts", tags=["Transcripts"])
app.include_router(ai.router, prefix="/ai", tags=["AI"])
app.include_router(shares.router, prefix="/shares", tags=["Shares"])
app.include_router(search.router, prefix="/search", tags=["Search"])
app.include_router(import_export.router, prefix="/import", tags=["Import/Export"])


@app.get("/")
async def root():
    """Root endpoint."""
    return {"message": "Dictation Studio API", "version": "0.1.0"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
