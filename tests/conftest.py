"""Pytest configuration and shared fixtures for Todo App tests.

This module provides common fixtures used across unit and integration tests.
"""

from datetime import UTC, datetime
from uuid import UUID

import pytest


@pytest.fixture
def sample_uuid() -> UUID:
    """Provide a consistent UUID for testing.

    Returns:
        A fixed UUID for predictable test assertions.
    """
    return UUID("a1b2c3d4-e5f6-4789-abcd-ef0123456789")


@pytest.fixture
def sample_timestamp() -> datetime:
    """Provide a consistent timestamp for testing.

    Returns:
        A fixed UTC datetime for predictable test assertions.
    """
    return datetime(2025, 12, 28, 10, 30, 0, tzinfo=UTC)


@pytest.fixture
def valid_title() -> str:
    """Provide a valid task title for testing.

    Returns:
        A string that meets title validation requirements.
    """
    return "Buy groceries"


@pytest.fixture
def valid_description() -> str:
    """Provide a valid task description for testing.

    Returns:
        A sample description string.
    """
    return "Milk, eggs, bread, and butter"


@pytest.fixture
def long_title() -> str:
    """Provide a title that exceeds the maximum length.

    Returns:
        A string longer than 200 characters.
    """
    return "A" * 201


@pytest.fixture
def max_length_title() -> str:
    """Provide a title at exactly the maximum length.

    Returns:
        A string of exactly 200 characters.
    """
    return "A" * 200
