"""Data models for the Todo App.

This module defines the Task entity using Pydantic for validation
and custom exception classes for error handling.
"""

from datetime import UTC, datetime
from uuid import UUID, uuid4

from pydantic import BaseModel, Field, field_validator


class TaskError(Exception):
    """Base exception for task-related errors.

    All custom exceptions in the Todo App inherit from this class,
    allowing for catch-all error handling when needed.
    """

    pass


class TaskNotFoundError(TaskError):
    """Raised when a task ID doesn't match any stored task.

    This exception is raised when attempting to retrieve, update,
    delete, or toggle a task that does not exist in storage.
    """

    pass


class MultipleTasksFoundError(TaskError):
    """Raised when a partial ID matches multiple tasks.

    This exception is raised when a partial ID lookup returns
    more than one matching task, requiring more specific input.
    """

    pass


class PartialIdTooShortError(TaskError):
    """Raised when partial ID is less than 8 characters.

    Partial IDs must be at least 8 characters to provide
    reasonable uniqueness for task lookups.
    """

    pass


class Task(BaseModel):
    """A todo task with validation.

    Represents a single todo item with automatic UUID generation,
    timestamp management, and title validation.

    Attributes:
        id: Unique identifier (UUID v4), auto-generated if not provided.
        title: Task name (1-200 characters after whitespace stripping).
        description: Additional details (optional, defaults to empty string).
        completed: Whether the task is done (defaults to False).
        created_at: When the task was created (defaults to current UTC time).
        updated_at: When the task was last modified (defaults to current UTC time).

    Example:
        >>> task = Task(title="Buy groceries")
        >>> task.completed
        False
        >>> task.title
        'Buy groceries'
    """

    id: UUID = Field(default_factory=uuid4)
    title: str = Field(min_length=1, max_length=200)
    description: str = Field(default="")
    completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

    model_config = {
        "frozen": False,  # Allow updates to task fields
        "str_strip_whitespace": True,  # Strip whitespace from title
    }

    @field_validator("title", mode="after")
    @classmethod
    def validate_title_not_empty_after_strip(cls, value: str) -> str:
        """Validate that title is not empty after whitespace stripping.

        Args:
            value: The title value after initial validation.

        Returns:
            The validated title.

        Raises:
            ValueError: If the title is empty or whitespace-only.
        """
        if not value or not value.strip():
            raise ValueError("Title cannot be empty or whitespace-only")
        return value
