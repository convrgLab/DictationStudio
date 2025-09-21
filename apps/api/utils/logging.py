"""Logging configuration."""

import structlog
import uuid
from typing import Any, Dict


def configure_logging() -> None:
    """Configure structured logging."""
    structlog.configure(
        processors=[
            structlog.contextvars.merge_contextvars,
            structlog.processors.add_log_level,
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.dev.ConsoleRenderer() if structlog.get_config().get("dev", True) else structlog.processors.JSONRenderer(),
        ],
        wrapper_class=structlog.make_filtering_bound_logger(20),  # INFO level
        logger_factory=structlog.WriteLoggerFactory(),
        cache_logger_on_first_use=True,
    )


def get_logger(name: str) -> structlog.BoundLogger:
    """Get a structured logger."""
    return structlog.get_logger(name)


def log_request(logger: structlog.BoundLogger, request_id: str, method: str, path: str, status_code: int, duration_ms: float, ip: str) -> None:
    """Log a request."""
    logger.info(
        "Request completed",
        request_id=request_id,
        method=method,
        path=path,
        status_code=status_code,
        duration_ms=duration_ms,
        ip=ip,
    )


def generate_request_id() -> str:
    """Generate a unique request ID."""
    return str(uuid.uuid4())
