"""
utils.py
--------
Contains helper functions for unique IDs and timestamps.

WHY:
- Keeps models clean
- Centralizes identity and time management
- Easier to modify later if we switch UUID generation or timestamp format
"""

import uuid
from datetime import datetime, timezone


def generate_id() -> str:
    """
    Generate a unique identifier for any entity (user or message).

    Returns:
        str: UUID string
    """
    return str(uuid.uuid4())


def current_timestamp() -> str:
    """
    Return the current UTC timestamp in ISO 8601 format.

    Returns:
        str: ISO-formatted timestamp, e.g. '2026-01-06T14:32:10+00:00'

    WHY:
    - Human-readable
    - Sortable as string
    - JSON-friendly
    """
    return datetime.now(timezone.utc).isoformat()
