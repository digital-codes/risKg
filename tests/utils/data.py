"""Synthetic data utilities for unit tests.

These functions return plain Python data structures that mimic the shape of
real model objects without persisting anything to a database. They are used
to replace mocking in the test suite.
"""

from typing import Dict, List


def create_test_user() -> Dict[str, str]:
    """Return a dictionary representing a minimal user entity.

    The fields correspond to the columns expected by the code under test.
    """
    return {
        "id": 1,
        "username": "test_user",
        "email": "test@example.com",
        "is_active": True,
    }


def create_test_document() -> Dict[str, str]:
    """Return a dictionary representing a minimal document entity.
    """
    return {
        "id": 1,
        "title": "Sample Document",
        "content": "Lorem ipsum",
        "owner_id": 1,
    }

# Add more generators as needed for other models.
