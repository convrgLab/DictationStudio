"""ID generation utilities."""

import uuid


def uuid4_str() -> str:
    """Generate a UUID4 as string."""
    return str(uuid.uuid4())
