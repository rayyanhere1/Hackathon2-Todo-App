"""Unit tests for Todo App service layer.

Tests the TaskService class for business logic operations.
TDD: These tests are written FIRST before implementation.
"""

from datetime import UTC, datetime
from pathlib import Path
from uuid import UUID

import pytest

from todo_app.models import (
    MultipleTasksFoundError,
    PartialIdTooShortError,
    Task,
    TaskNotFoundError,
)
from todo_app.service import TaskService
from todo_app.storage import TaskStore


@pytest.fixture
def service(tmp_path: Path) -> TaskService:
    """Provide a fresh TaskService instance for testing.

    Args:
        tmp_path: Pytest temporary directory fixture.

    Returns:
        A new TaskService with an empty TaskStore using a temp file.
    """
    store = TaskStore(file_path=tmp_path / "test_tasks.json")
    return TaskService(store)


@pytest.fixture
def service_with_tasks(service: TaskService) -> TaskService:
    """Provide a TaskService with pre-populated tasks.

    Args:
        service: A fresh TaskService fixture.

    Returns:
        TaskService with three tasks added.
    """
    service.create_task("Task 1", "Description 1")
    service.create_task("Task 2", "Description 2")
    service.create_task("Task 3")
    return service


class TestTaskServiceCreateTask:
    """Tests for TaskService.create_task method."""

    def test_create_task_with_title_only(self, service: TaskService) -> None:
        """Test creating a task with only a title.

        Args:
            service: A fresh TaskService fixture.
        """
        task = service.create_task("Buy groceries")

        assert task.title == "Buy groceries"
        assert task.description == ""
        assert task.completed is False
        assert isinstance(task.id, UUID)

    def test_create_task_with_title_and_description(
        self, service: TaskService
    ) -> None:
        """Test creating a task with title and description.

        Args:
            service: A fresh TaskService fixture.
        """
        task = service.create_task("Buy groceries", "Milk, eggs, bread")

        assert task.title == "Buy groceries"
        assert task.description == "Milk, eggs, bread"

    def test_create_task_sets_timestamps(self, service: TaskService) -> None:
        """Test that creating a task sets UTC timestamps.

        Args:
            service: A fresh TaskService fixture.
        """
        before = datetime.now(UTC)
        task = service.create_task("Test task")
        after = datetime.now(UTC)

        assert before <= task.created_at <= after
        assert before <= task.updated_at <= after

    def test_create_task_stores_in_store(self, service: TaskService) -> None:
        """Test that created task is retrievable from store.

        Args:
            service: A fresh TaskService fixture.
        """
        task = service.create_task("Test task")

        tasks = service.list_tasks()
        assert len(tasks) == 1
        assert tasks[0].id == task.id


class TestTaskServiceListTasks:
    """Tests for TaskService.list_tasks method."""

    def test_list_tasks_returns_empty_initially(self, service: TaskService) -> None:
        """Test that list_tasks returns empty list when no tasks.

        Args:
            service: A fresh TaskService fixture.
        """
        tasks = service.list_tasks()
        assert tasks == []

    def test_list_tasks_returns_all_tasks(
        self, service_with_tasks: TaskService
    ) -> None:
        """Test that list_tasks returns all stored tasks.

        Args:
            service_with_tasks: A TaskService with pre-populated tasks.
        """
        tasks = service_with_tasks.list_tasks()
        assert len(tasks) == 3


class TestTaskServiceGetTask:
    """Tests for TaskService.get_task method."""

    def test_get_task_with_full_uuid(self, service: TaskService) -> None:
        """Test getting a task with full UUID.

        Args:
            service: A fresh TaskService fixture.
        """
        created = service.create_task("Test task")
        full_uuid = str(created.id)

        retrieved = service.get_task(full_uuid)

        assert retrieved.id == created.id
        assert retrieved.title == "Test task"

    def test_get_task_with_partial_id(self, service: TaskService) -> None:
        """Test getting a task with partial ID (8+ chars).

        Args:
            service: A fresh TaskService fixture.
        """
        created = service.create_task("Test task")
        partial_id = created.id.hex[:8]

        retrieved = service.get_task(partial_id)

        assert retrieved.id == created.id

    def test_get_task_raises_not_found_error(self, service: TaskService) -> None:
        """Test that get_task raises TaskNotFoundError for invalid ID.

        Args:
            service: A fresh TaskService fixture.
        """
        with pytest.raises(TaskNotFoundError) as exc_info:
            service.get_task("00000000")

        assert "No task found" in str(exc_info.value)


class TestTaskServiceUpdateTask:
    """Tests for TaskService.update_task method."""

    def test_update_task_title(self, service: TaskService) -> None:
        """Test updating task title.

        Args:
            service: A fresh TaskService fixture.
        """
        task = service.create_task("Original title")
        task_id = task.id.hex[:8]

        updated = service.update_task(task_id, title="New title", description=None)

        assert updated.title == "New title"

    def test_update_task_description(self, service: TaskService) -> None:
        """Test updating task description.

        Args:
            service: A fresh TaskService fixture.
        """
        task = service.create_task("Test", "Original description")
        task_id = task.id.hex[:8]

        updated = service.update_task(task_id, title=None, description="New description")

        assert updated.description == "New description"

    def test_update_task_clears_description(self, service: TaskService) -> None:
        """Test clearing task description with empty string.

        Args:
            service: A fresh TaskService fixture.
        """
        task = service.create_task("Test", "Has description")
        task_id = task.id.hex[:8]

        updated = service.update_task(task_id, title=None, description="")

        assert updated.description == ""

    def test_update_task_refreshes_updated_at(self, service: TaskService) -> None:
        """Test that update refreshes updated_at timestamp.

        Args:
            service: A fresh TaskService fixture.
        """
        task = service.create_task("Test")
        original_updated_at = task.updated_at
        task_id = task.id.hex[:8]

        # Small delay to ensure timestamp difference
        import time
        time.sleep(0.01)

        updated = service.update_task(task_id, title="Updated", description=None)

        assert updated.updated_at > original_updated_at

    def test_update_task_raises_not_found_error(self, service: TaskService) -> None:
        """Test that update_task raises TaskNotFoundError for invalid ID.

        Args:
            service: A fresh TaskService fixture.
        """
        with pytest.raises(TaskNotFoundError):
            service.update_task("00000000", title="New title", description=None)


class TestTaskServiceDeleteTask:
    """Tests for TaskService.delete_task method."""

    def test_delete_task_removes_from_store(self, service: TaskService) -> None:
        """Test that delete_task removes the task.

        Args:
            service: A fresh TaskService fixture.
        """
        task = service.create_task("Test task")
        task_id = task.id.hex[:8]

        service.delete_task(task_id)

        assert len(service.list_tasks()) == 0

    def test_delete_task_raises_not_found_error(self, service: TaskService) -> None:
        """Test that delete_task raises TaskNotFoundError for invalid ID.

        Args:
            service: A fresh TaskService fixture.
        """
        with pytest.raises(TaskNotFoundError):
            service.delete_task("00000000")


class TestTaskServiceToggleComplete:
    """Tests for TaskService.toggle_complete method."""

    def test_toggle_complete_marks_task_done(self, service: TaskService) -> None:
        """Test toggling pending task to complete.

        Args:
            service: A fresh TaskService fixture.
        """
        task = service.create_task("Test task")
        assert task.completed is False
        task_id = task.id.hex[:8]

        toggled = service.toggle_complete(task_id)

        assert toggled.completed is True

    def test_toggle_complete_marks_task_pending(self, service: TaskService) -> None:
        """Test toggling completed task to pending.

        Args:
            service: A fresh TaskService fixture.
        """
        task = service.create_task("Test task")
        task_id = task.id.hex[:8]
        service.toggle_complete(task_id)  # Mark complete

        toggled = service.toggle_complete(task_id)  # Mark incomplete

        assert toggled.completed is False

    def test_toggle_complete_refreshes_updated_at(self, service: TaskService) -> None:
        """Test that toggle refreshes updated_at timestamp.

        Args:
            service: A fresh TaskService fixture.
        """
        task = service.create_task("Test")
        original_updated_at = task.updated_at
        task_id = task.id.hex[:8]

        import time
        time.sleep(0.01)

        toggled = service.toggle_complete(task_id)

        assert toggled.updated_at > original_updated_at

    def test_toggle_complete_raises_not_found_error(self, service: TaskService) -> None:
        """Test that toggle_complete raises TaskNotFoundError for invalid ID.

        Args:
            service: A fresh TaskService fixture.
        """
        with pytest.raises(TaskNotFoundError):
            service.toggle_complete("00000000")


class TestTaskServicePartialIdValidation:
    """Tests for partial ID validation and collision handling (FR-008)."""

    def test_partial_id_too_short_raises_error(self, service: TaskService) -> None:
        """Test that partial ID < 8 chars raises PartialIdTooShortError.

        Args:
            service: A fresh TaskService fixture.
        """
        service.create_task("Test task")

        with pytest.raises(PartialIdTooShortError) as exc_info:
            service.get_task("1234567")  # 7 chars

        assert "at least 8 characters" in str(exc_info.value)

    def test_partial_id_exactly_8_chars_works(self, service: TaskService) -> None:
        """Test that partial ID of exactly 8 chars works.

        Args:
            service: A fresh TaskService fixture.
        """
        task = service.create_task("Test task")
        partial_id = task.id.hex[:8]

        retrieved = service.get_task(partial_id)

        assert retrieved.id == task.id

    def test_partial_id_matching_zero_tasks_raises_not_found(
        self, service: TaskService
    ) -> None:
        """Test that partial ID matching 0 tasks raises TaskNotFoundError.

        Args:
            service: A fresh TaskService fixture.
        """
        service.create_task("Test task")

        with pytest.raises(TaskNotFoundError) as exc_info:
            service.get_task("00000000")  # Won't match any UUID

        assert "No task found" in str(exc_info.value)

    def test_partial_id_matching_one_task_returns_task(
        self, service: TaskService
    ) -> None:
        """Test that partial ID matching exactly 1 task returns that task.

        Args:
            service: A fresh TaskService fixture.
        """
        task = service.create_task("Test task")
        partial_id = task.id.hex[:10]  # 10 chars for more specificity

        retrieved = service.get_task(partial_id)

        assert retrieved.id == task.id
        assert retrieved.title == "Test task"

    def test_partial_id_matching_multiple_tasks_raises_error(self) -> None:
        """Test that partial ID matching multiple tasks raises MultipleTasksFoundError."""
        store = TaskStore()
        service = TaskService(store)

        # Manually create tasks with similar UUID prefixes
        task1_id = UUID("a1b2c3d4-0000-4000-8000-000000000001")
        task2_id = UUID("a1b2c3d4-0000-4000-8000-000000000002")
        task1 = Task(id=task1_id, title="Task 1")
        task2 = Task(id=task2_id, title="Task 2")
        store.add(task1)
        store.add(task2)

        with pytest.raises(MultipleTasksFoundError) as exc_info:
            service.get_task("a1b2c3d4")

        assert "Multiple tasks match" in str(exc_info.value)

    def test_partial_id_validation_applies_to_all_operations(
        self, service: TaskService
    ) -> None:
        """Test that partial ID validation applies to update, delete, and toggle.

        Args:
            service: A fresh TaskService fixture.
        """
        service.create_task("Test task")

        # Test each operation with too-short ID
        with pytest.raises(PartialIdTooShortError):
            service.update_task("1234567", title="New", description=None)

        with pytest.raises(PartialIdTooShortError):
            service.delete_task("1234567")

        with pytest.raises(PartialIdTooShortError):
            service.toggle_complete("1234567")


class TestTaskServiceResolveTaskId:
    """Tests for the internal _resolve_task_id method behavior."""

    def test_full_uuid_with_hyphens_works(self, service: TaskService) -> None:
        """Test that full UUID with hyphens is accepted.

        Args:
            service: A fresh TaskService fixture.
        """
        task = service.create_task("Test task")
        full_uuid = str(task.id)  # UUID with hyphens

        retrieved = service.get_task(full_uuid)

        assert retrieved.id == task.id

    def test_full_uuid_without_hyphens_works(self, service: TaskService) -> None:
        """Test that full UUID without hyphens is accepted.

        Args:
            service: A fresh TaskService fixture.
        """
        task = service.create_task("Test task")
        full_uuid_no_hyphens = task.id.hex  # UUID without hyphens

        retrieved = service.get_task(full_uuid_no_hyphens)

        assert retrieved.id == task.id

    def test_case_insensitive_matching(self, service: TaskService) -> None:
        """Test that partial ID matching is case-insensitive.

        Args:
            service: A fresh TaskService fixture.
        """
        task = service.create_task("Test task")
        partial_upper = task.id.hex[:8].upper()

        retrieved = service.get_task(partial_upper)

        assert retrieved.id == task.id
