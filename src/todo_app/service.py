"""Business logic layer for the Todo App.

This module provides the TaskService class that orchestrates
task operations, enforces business rules, and manages timestamps.
"""

from datetime import UTC, datetime
from uuid import UUID

from todo_app.models import (
    MultipleTasksFoundError,
    PartialIdTooShortError,
    Task,
    TaskNotFoundError,
)
from todo_app.storage import TaskStore


class TaskService:
    """Service layer for task management operations.

    Orchestrates business logic between the CLI and storage layers.
    Handles task creation, retrieval, updates, deletion, and status toggling.
    Enforces partial ID validation (minimum 8 characters) and handles collisions.

    Attributes:
        _store: The underlying TaskStore for persistence.

    Example:
        >>> store = TaskStore()
        >>> service = TaskService(store)
        >>> task = service.create_task("Buy groceries")
        >>> task.title
        'Buy groceries'
    """

    MIN_PARTIAL_ID_LENGTH = 8

    def __init__(self, store: TaskStore) -> None:
        """Initialize TaskService with a TaskStore.

        Args:
            store: The TaskStore instance for task persistence.
        """
        self._store = store

    def create_task(self, title: str, description: str = "") -> Task:
        """Create a new task with the given title and optional description.

        Args:
            title: The task title (1-200 characters).
            description: Optional task description.

        Returns:
            The newly created Task object with generated UUID and timestamps.

        Raises:
            pydantic.ValidationError: If title validation fails.
        """
        task = Task(title=title, description=description)
        self._store.add(task)
        return task

    def list_tasks(self) -> list[Task]:
        """Retrieve all tasks from storage.

        Returns:
            A list of all Task objects. Empty list if no tasks exist.
        """
        return self._store.get_all()

    def get_task(self, task_id: str) -> Task:
        """Retrieve a task by full UUID or partial ID.

        Args:
            task_id: Full UUID (with or without hyphens) or partial ID
                    (minimum 8 characters).

        Returns:
            The matching Task object.

        Raises:
            PartialIdTooShortError: If partial ID is less than 8 characters.
            TaskNotFoundError: If no task matches the given ID.
            MultipleTasksFoundError: If multiple tasks match the partial ID.
        """
        resolved_id = self._resolve_task_id(task_id)
        task = self._store.get(resolved_id)
        if task is None:
            raise TaskNotFoundError(f"No task found matching '{task_id}'")
        return task

    def update_task(
        self, task_id: str, title: str | None, description: str | None
    ) -> Task:
        """Update a task's title and/or description.

        Args:
            task_id: Full UUID or partial ID (minimum 8 characters).
            title: New title (None to keep existing).
            description: New description (None to keep existing, "" to clear).

        Returns:
            The updated Task object.

        Raises:
            PartialIdTooShortError: If partial ID is less than 8 characters.
            TaskNotFoundError: If no task matches the given ID.
            MultipleTasksFoundError: If multiple tasks match the partial ID.
            pydantic.ValidationError: If new title validation fails.
        """
        resolved_id = self._resolve_task_id(task_id)
        task = self._store.get(resolved_id)
        if task is None:
            raise TaskNotFoundError(f"No task found matching '{task_id}'")

        if title is not None:
            task.title = title
        if description is not None:
            task.description = description

        task.updated_at = datetime.now(UTC)
        self._store.update(task)
        return task

    def delete_task(self, task_id: str) -> None:
        """Delete a task by full UUID or partial ID.

        Args:
            task_id: Full UUID or partial ID (minimum 8 characters).

        Raises:
            PartialIdTooShortError: If partial ID is less than 8 characters.
            TaskNotFoundError: If no task matches the given ID.
            MultipleTasksFoundError: If multiple tasks match the partial ID.
        """
        resolved_id = self._resolve_task_id(task_id)
        deleted = self._store.delete(resolved_id)
        if not deleted:
            raise TaskNotFoundError(f"No task found matching '{task_id}'")

    def toggle_complete(self, task_id: str) -> Task:
        """Toggle a task's completion status.

        Args:
            task_id: Full UUID or partial ID (minimum 8 characters).

        Returns:
            The updated Task object with toggled completion status.

        Raises:
            PartialIdTooShortError: If partial ID is less than 8 characters.
            TaskNotFoundError: If no task matches the given ID.
            MultipleTasksFoundError: If multiple tasks match the partial ID.
        """
        resolved_id = self._resolve_task_id(task_id)
        task = self._store.get(resolved_id)
        if task is None:
            raise TaskNotFoundError(f"No task found matching '{task_id}'")

        task.completed = not task.completed
        task.updated_at = datetime.now(UTC)
        self._store.update(task)
        return task

    def _resolve_task_id(self, input_id: str) -> UUID:
        """Resolve a full or partial task ID to a single UUID.

        Validates that partial IDs are at least 8 characters and handles
        collision detection when multiple tasks match.

        Args:
            input_id: Full UUID (with or without hyphens) or partial ID
                     (minimum 8 characters).

        Returns:
            The resolved UUID.

        Raises:
            PartialIdTooShortError: If partial ID is less than 8 characters.
            TaskNotFoundError: If no tasks match the ID.
            MultipleTasksFoundError: If multiple tasks match the partial ID.
        """
        # Normalize: remove hyphens for comparison
        normalized = input_id.replace("-", "").lower()

        # Check minimum length for partial IDs
        if len(normalized) < self.MIN_PARTIAL_ID_LENGTH:
            raise PartialIdTooShortError(
                f"Partial ID must be at least {self.MIN_PARTIAL_ID_LENGTH} "
                f"characters (got {len(normalized)})"
            )

        # Try exact match first (full UUID)
        if len(normalized) == 32:  # Full UUID without hyphens
            try:
                uuid_obj = UUID(input_id)
                task = self._store.get(uuid_obj)
                if task:
                    return uuid_obj
            except ValueError:
                pass  # Invalid UUID format, try partial match

        # Partial match
        matches = self._store.find_by_partial_id(normalized)

        if len(matches) == 0:
            raise TaskNotFoundError(f"No task found matching '{input_id}'")
        if len(matches) > 1:
            raise MultipleTasksFoundError(
                f"Multiple tasks match '{input_id}'. Please provide more characters."
            )

        return matches[0].id
