"""Pagination utilities."""

from typing import Generic, TypeVar, List, Optional

T = TypeVar('T')


class PaginationParams:
    """Pagination parameters."""
    
    def __init__(self, page: int = 1, size: int = 20, max_size: int = 100):
        """Initialize pagination parameters.
        
        Args:
            page: Page number (1-based)
            size: Page size
            max_size: Maximum allowed page size
        """
        self.page = max(1, page)
        self.size = min(max(1, size), max_size)
        self.offset = (self.page - 1) * self.size


class PaginatedResponse(Generic[T]):
    """Paginated response."""
    
    def __init__(
        self,
        items: List[T],
        total: int,
        page: int,
        size: int
    ):
        """Initialize paginated response.
        
        Args:
            items: List of items for this page
            total: Total number of items
            page: Current page number
            size: Page size
        """
        self.items = items
        self.total = total
        self.page = page
        self.size = size
    
    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "items": self.items,
            "total": self.total,
            "page": self.page,
            "size": self.size
        }
    
    @property
    def total_pages(self) -> int:
        """Get total number of pages."""
        return (self.total + self.size - 1) // self.size if self.total > 0 else 1
    
    @property
    def has_next(self) -> bool:
        """Check if there's a next page."""
        return self.page < self.total_pages
    
    @property
    def has_prev(self) -> bool:
        """Check if there's a previous page."""
        return self.page > 1
    
    @property
    def pages(self) -> int:
        """Get total number of pages (alias for total_pages)."""
        return self.total_pages


def paginate(query, pagination: PaginationParams):
    """Paginate a SQLAlchemy query.
    
    Args:
        query: SQLAlchemy query object
        pagination: Pagination parameters
        
    Returns:
        PaginatedResponse with items, total, page, size, and pages
    """
    # Get total count
    total = query.count()
    
    # Apply pagination
    items = query.offset(pagination.offset).limit(pagination.size).all()
    
    return PaginatedResponse(
        items=items,
        total=total,
        page=pagination.page,
        size=pagination.size
    )
