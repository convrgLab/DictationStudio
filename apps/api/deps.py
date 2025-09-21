"""FastAPI dependencies."""

from fastapi import Depends, HTTPException, Header, status
from sqlalchemy.orm import Session

from apps.api.db import get_db
from apps.api.config import settings
from apps.api.utils.pagination import PaginationParams


def get_api_key_or_401(x_api_key: str = Header(None)) -> str:
    """Get API key from header or raise 401."""
    if not settings.api_key:
        return "no-auth-required"
    
    if not x_api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "error": {
                    "code": "unauthorized",
                    "message": "Missing or invalid API key"
                }
            }
        )
    
    if x_api_key != settings.api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "error": {
                    "code": "unauthorized",
                    "message": "Missing or invalid API key"
                }
            }
        )
    
    return x_api_key


def get_pagination_params(
    page: int = 1,
    size: int = 20
) -> PaginationParams:
    """Get pagination parameters."""
    return PaginationParams(page=page, size=size)


# Alias for backward compatibility
get_api_key = get_api_key_or_401

# Common dependencies
DatabaseDep = Depends(get_db)
AuthDep = Depends(get_api_key_or_401)
PaginationDep = Depends(get_pagination_params)
