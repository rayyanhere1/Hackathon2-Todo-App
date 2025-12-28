"""JSON file storage layer for the Todo App.

This module provides the TaskStore class for managing task persistence
using a JSON file with O(1) in-memory lookups by UUID.
"""

import json
from datetime import datetime
from pathlib import Path
from uuid import UUID

from todo_app.models import Task


class TaskStore:
    """JSON file-backed storage for Task entities.

    Uses a dictionary for O(1) operations by UUID key, with automatic
    persistence to a JSON file. Data is loaded on initialization and
    saved automatically after every modification.

    Attributes:
        _tasks: Internal dictionary mapping UUID to Task objects.
        _file_path: Path to the JSON storage file.

    Example:
        >>> store = TaskStore()
        >>> task = Task(title="Buy groceries")
        >>> store.add(task)
        >>> retrieved = store.get(task.id)
        >>> retrieved.title
        'Buy groceries'
    """

    DEFAULT_FILE_NAME = "tasks.json"

    def __init__(self, file_path: Path | str | None = None) -> None:
        """Initialize TaskStore and load existing tasks from file.

        Args:
            file_path: Optional path to the JSON storage file.
                      Defaults to 'tasks.json' in the current directory.
        """
        if file_path is None:
            self._file_path = Path(self.DEFAULT_FILE_NAME)
        else:
            self._file_path = Path(file_path)

        self._tasks: dict[UUID, Task] = {}
        self._load()

    def _load(self) -> None:
        """Load tasks from the JSON file if it exists."""
        if not self._file_path.exists():
            return

        try:
            with open(self._file_path, encoding="utf-8") as f:
                data = json.load(f)

            for task_data in data:
                task = Task(
                    id=UUID(task_data["id"]),
                    title=task_data["title"],
                    description=task_data.get("description", ""),
                    completed=task_data.get("completed", False),
                    created_at=datetime.fromisoformat(task_data["created_at"]),
                    updated_at=datetime.fromisoformat(task_data["updated_at"]),
                )
                self._tasks[task.id] = task
        except (json.JSONDecodeError, KeyError, ValueError):
            # If file is corrupted, start fresh
            self._tasks = {}

    def _save(self) -> None:
        """Save all tasks to the JSON file."""
        data = []
        for task in self._tasks.values():
            data.append({
                "id": str(task.id),
                "title": task.title,
                "description": task.description,
                "completed": task.completed,
                "created_at": task.created_at.isoformat(),
                "updated_at": task.updated_at.isoformat(),
            })

        with open(self._file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def add(self, task: Task) -> None:
        """Store a new task or overwrite existing task with same ID.

        Args:
            task: The Task object to store.
        """
        self._tasks[task.id] = task
        self._save()

    def get(self, task_id: UUID) -> Task | None:
        """Retrieve a task by its exact UUID.

        Args:
            task_id: The UUID of the task to retrieve.

        Returns:
            The Task object if found, None otherwise.
        """
        return self._tasks.get(task_id)

    def get_all(self) -> list[Task]:
        """Retrieve all stored tasks.

        Returns:
            A new list containing all Task objects in the store.
            Returns an empty list if no tasks exist.
        """
        return list(self._tasks.values())

    def update(self, task: Task) -> None:
        """Update an existing task in the store.

        Replaces the stored task with the provided task object.
        The task must already exist in the store (same UUID).

        Args:
            task: The Task object with updated values.
        """
        self._tasks[task.id] = task
        self._save()

    def delete(self, task_id: UUID) -> bool:
        """Remove a task from the store by UUID.

        Args:
            task_id: The UUID of the task to delete.

        Returns:
            True if the task was found and deleted, False otherwise.
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            self._save()
            return True
        return False

    def find_by_partial_id(self, partial_id: str) -> list[Task]:
        """Find tasks where UUID starts with the given partial ID.

        Performs case-insensitive prefix matching on the UUID
        string representation (without hyphens).

        Args:
            partial_id: The partial UUID string to match (minimum 1 character).
                       Can be any length up to the full 32-character UUID.

        Returns:
            A list of Task objects whose UUIDs start with the partial ID.
            Returns an empty list if no matches are found.

        Example:
            >>> store = TaskStore()
            >>> task = Task(title="Test")  # id: a1b2c3d4-...
            >>> store.add(task)
            >>> matches = store.find_by_partial_id("a1b2c3d4")
            >>> len(matches)
            1
        """
        normalized_partial = partial_id.lower().replace("-", "")
        matches: list[Task] = []

        for task_id, task in self._tasks.items():
            # Convert UUID to string without hyphens for comparison
            uuid_str = task_id.hex.lower()
            if uuid_str.startswith(normalized_partial):
                matches.append(task)

        return matches

    def clear(self) -> None:
        """Remove all tasks from the store and delete the file."""
        self._tasks = {}
        if self._file_path.exists():
            self._file_path.unlink()
