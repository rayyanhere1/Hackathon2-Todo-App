"""Unit tests for Todo App storage layer.

Tests the TaskStore class for JSON file-backed task storage operations.
TDD: These tests are written FIRST before implementation.
"""

from pathlib import Path
from uuid import UUID, uuid4

import pytest

from todo_app.models import Task
from todo_app.storage import TaskStore


@pytest.fixture
def temp_store(tmp_path: Path) -> TaskStore:
    """Create a TaskStore with a temporary file path."""
    return TaskStore(file_path=tmp_path / "test_tasks.json")


class TestTaskStoreBasicOperations:
    """Tests for basic CRUD operations on TaskStore."""

    def test_add_task_stores_task(self, tmp_path: Path, valid_title: str) -> None:
        """Test that adding a task stores it in the store.

        Args:
            tmp_path: Pytest temporary directory fixture.
            valid_title: A valid task title fixture.
        """
        store = TaskStore(file_path=tmp_path / "tasks.json")
        task = Task(title=valid_title)

        store.add(task)

        assert store.get(task.id) == task

    def test_get_returns_none_for_nonexistent_id(self, tmp_path: Path) -> None:
        """Test that get returns None for non-existent task ID."""
        store = TaskStore(file_path=tmp_path / "tasks.json")
        random_id = uuid4()

        result = store.get(random_id)

        assert result is None

    def test_get_all_returns_empty_list_initially(self, tmp_path: Path) -> None:
        """Test that get_all returns empty list when store is empty."""
        store = TaskStore(file_path=tmp_path / "tasks.json")

        result = store.get_all()

        assert result == []

    def test_get_all_returns_all_tasks(self, tmp_path: Path, valid_title: str) -> None:
        """Test that get_all returns all stored tasks.

        Args:
            tmp_path: Pytest temporary directory fixture.
            valid_title: A valid task title fixture.
        """
        store = TaskStore(file_path=tmp_path / "tasks.json")
        task1 = Task(title=valid_title)
        task2 = Task(title="Second task")
        task3 = Task(title="Third task")

        store.add(task1)
        store.add(task2)
        store.add(task3)

        result = store.get_all()

        assert len(result) == 3
        assert task1 in result
        assert task2 in result
        assert task3 in result

    def test_update_modifies_existing_task(
        self, tmp_path: Path, valid_title: str
    ) -> None:
        """Test that update modifies an existing task.

        Args:
            tmp_path: Pytest temporary directory fixture.
            valid_title: A valid task title fixture.
        """
        store = TaskStore(file_path=tmp_path / "tasks.json")
        task = Task(title=valid_title)
        store.add(task)

        task.title = "Updated title"
        task.completed = True
        store.update(task)

        retrieved = store.get(task.id)
        assert retrieved is not None
        assert retrieved.title == "Updated title"
        assert retrieved.completed is True

    def test_delete_removes_task(self, tmp_path: Path, valid_title: str) -> None:
        """Test that delete removes a task from the store.

        Args:
            tmp_path: Pytest temporary directory fixture.
            valid_title: A valid task title fixture.
        """
        store = TaskStore(file_path=tmp_path / "tasks.json")
        task = Task(title=valid_title)
        store.add(task)

        result = store.delete(task.id)

        assert result is True
        assert store.get(task.id) is None

    def test_delete_returns_false_for_nonexistent_id(self, tmp_path: Path) -> None:
        """Test that delete returns False for non-existent task ID."""
        store = TaskStore(file_path=tmp_path / "tasks.json")
        random_id = uuid4()

        result = store.delete(random_id)

        assert result is False

    def test_multiple_adds_with_same_id_overwrites(
        self, tmp_path: Path, sample_uuid: UUID, valid_title: str
    ) -> None:
        """Test that adding a task with existing ID overwrites.

        Args:
            tmp_path: Pytest temporary directory fixture.
            sample_uuid: A fixed UUID fixture.
            valid_title: A valid task title fixture.
        """
        store = TaskStore(file_path=tmp_path / "tasks.json")
        task1 = Task(id=sample_uuid, title=valid_title)
        task2 = Task(id=sample_uuid, title="Different title")

        store.add(task1)
        store.add(task2)

        result = store.get(sample_uuid)
        assert result is not None
        assert result.title == "Different title"


class TestTaskStorePartialIdMatching:
    """Tests for partial ID matching functionality."""

    def test_find_by_partial_id_with_exact_match(
        self, tmp_path: Path, valid_title: str
    ) -> None:
        """Test finding task with exact partial ID match.

        Args:
            tmp_path: Pytest temporary directory fixture.
            valid_title: A valid task title fixture.
        """
        store = TaskStore(file_path=tmp_path / "tasks.json")
        # Create task with known UUID prefix
        task_id = UUID("a1b2c3d4-e5f6-4789-abcd-ef0123456789")
        task = Task(id=task_id, title=valid_title)
        store.add(task)

        # Search with first 8 characters
        results = store.find_by_partial_id("a1b2c3d4")

        assert len(results) == 1
        assert results[0].id == task_id

    def test_find_by_partial_id_returns_empty_for_no_match(
        self, tmp_path: Path, valid_title: str
    ) -> None:
        """Test that find_by_partial_id returns empty list when no match.

        Args:
            tmp_path: Pytest temporary directory fixture.
            valid_title: A valid task title fixture.
        """
        store = TaskStore(file_path=tmp_path / "tasks.json")
        task = Task(title=valid_title)
        store.add(task)

        results = store.find_by_partial_id("00000000")

        assert results == []

    def test_find_by_partial_id_returns_multiple_matches(
        self, tmp_path: Path
    ) -> None:
        """Test that find_by_partial_id returns all matching tasks."""
        store = TaskStore(file_path=tmp_path / "tasks.json")
        # Create two tasks with similar UUID prefixes (manually constructed)
        task1_id = UUID("a1b2c3d4-0000-4000-8000-000000000001")
        task2_id = UUID("a1b2c3d4-0000-4000-8000-000000000002")
        task1 = Task(id=task1_id, title="Task 1")
        task2 = Task(id=task2_id, title="Task 2")

        store.add(task1)
        store.add(task2)

        results = store.find_by_partial_id("a1b2c3d4")

        assert len(results) == 2
        task_ids = {t.id for t in results}
        assert task1_id in task_ids
        assert task2_id in task_ids

    def test_find_by_partial_id_case_insensitive(
        self, tmp_path: Path, valid_title: str
    ) -> None:
        """Test that partial ID matching is case-insensitive.

        Args:
            tmp_path: Pytest temporary directory fixture.
            valid_title: A valid task title fixture.
        """
        store = TaskStore(file_path=tmp_path / "tasks.json")
        task_id = UUID("a1b2c3d4-e5f6-4789-abcd-ef0123456789")
        task = Task(id=task_id, title=valid_title)
        store.add(task)

        # Search with uppercase
        results = store.find_by_partial_id("A1B2C3D4")

        assert len(results) == 1
        assert results[0].id == task_id

    def test_find_by_partial_id_with_full_uuid(
        self, tmp_path: Path, valid_title: str
    ) -> None:
        """Test finding task with full UUID (without hyphens).

        Args:
            tmp_path: Pytest temporary directory fixture.
            valid_title: A valid task title fixture.
        """
        store = TaskStore(file_path=tmp_path / "tasks.json")
        task_id = UUID("a1b2c3d4-e5f6-4789-abcd-ef0123456789")
        task = Task(id=task_id, title=valid_title)
        store.add(task)

        # Search with full UUID without hyphens
        results = store.find_by_partial_id("a1b2c3d4e5f64789abcdef0123456789")

        assert len(results) == 1
        assert results[0].id == task_id

    def test_find_by_partial_id_longer_prefix_narrows_results(
        self, tmp_path: Path
    ) -> None:
        """Test that longer partial ID narrows search results."""
        store = TaskStore(file_path=tmp_path / "tasks.json")
        task1_id = UUID("a1b2c3d4-0000-4000-8000-000000000001")
        task2_id = UUID("a1b2c3d5-0000-4000-8000-000000000002")
        task1 = Task(id=task1_id, title="Task 1")
        task2 = Task(id=task2_id, title="Task 2")

        store.add(task1)
        store.add(task2)

        # 7 chars matches both (a1b2c3d)
        results_7 = store.find_by_partial_id("a1b2c3d")
        assert len(results_7) == 2

        # 8 chars narrows to one (a1b2c3d4)
        results_8 = store.find_by_partial_id("a1b2c3d4")
        assert len(results_8) == 1
        assert results_8[0].id == task1_id


class TestTaskStorePersistence:
    """Tests for JSON file persistence functionality."""

    def test_tasks_persist_after_store_reload(self, tmp_path: Path) -> None:
        """Test that tasks are persisted and can be loaded from file."""
        file_path = tmp_path / "persist_test.json"

        # Create store, add task, and let it go out of scope
        store1 = TaskStore(file_path=file_path)
        task = Task(title="Persistent Task")
        store1.add(task)
        task_id = task.id

        # Create new store instance pointing to same file
        store2 = TaskStore(file_path=file_path)

        # Task should be loaded from file
        loaded_task = store2.get(task_id)
        assert loaded_task is not None
        assert loaded_task.title == "Persistent Task"

    def test_multiple_tasks_persist(self, tmp_path: Path) -> None:
        """Test that multiple tasks are persisted correctly."""
        file_path = tmp_path / "multi_persist.json"

        store1 = TaskStore(file_path=file_path)
        task1 = Task(title="Task 1", description="Description 1")
        task2 = Task(title="Task 2", completed=True)
        store1.add(task1)
        store1.add(task2)

        store2 = TaskStore(file_path=file_path)
        assert len(store2.get_all()) == 2

    def test_delete_persists(self, tmp_path: Path) -> None:
        """Test that deletes are persisted to file."""
        file_path = tmp_path / "delete_persist.json"

        store1 = TaskStore(file_path=file_path)
        task = Task(title="To Delete")
        store1.add(task)
        store1.delete(task.id)

        store2 = TaskStore(file_path=file_path)
        assert store2.get(task.id) is None
        assert len(store2.get_all()) == 0

    def test_update_persists(self, tmp_path: Path) -> None:
        """Test that updates are persisted to file."""
        file_path = tmp_path / "update_persist.json"

        store1 = TaskStore(file_path=file_path)
        task = Task(title="Original")
        store1.add(task)
        task.title = "Updated"
        task.completed = True
        store1.update(task)

        store2 = TaskStore(file_path=file_path)
        loaded = store2.get(task.id)
        assert loaded is not None
        assert loaded.title == "Updated"
        assert loaded.completed is True

    def test_corrupted_file_starts_fresh(self, tmp_path: Path) -> None:
        """Test that corrupted JSON file is handled gracefully."""
        file_path = tmp_path / "corrupted.json"
        file_path.write_text("{ invalid json }")

        store = TaskStore(file_path=file_path)
        assert store.get_all() == []


class TestTaskStoreIsolation:
    """Tests for store instance isolation with different files."""

    def test_separate_stores_are_isolated(
        self, tmp_path: Path, valid_title: str
    ) -> None:
        """Test that separate TaskStore instances with different files are independent.

        Args:
            tmp_path: Pytest temporary directory fixture.
            valid_title: A valid task title fixture.
        """
        store1 = TaskStore(file_path=tmp_path / "store1.json")
        store2 = TaskStore(file_path=tmp_path / "store2.json")
        task = Task(title=valid_title)

        store1.add(task)

        assert store1.get(task.id) == task
        assert store2.get(task.id) is None

    def test_get_all_returns_copy_not_reference(
        self, tmp_path: Path, valid_title: str
    ) -> None:
        """Test that get_all returns a copy, not the internal list.

        Args:
            tmp_path: Pytest temporary directory fixture.
            valid_title: A valid task title fixture.
        """
        store = TaskStore(file_path=tmp_path / "tasks.json")
        task = Task(title=valid_title)
        store.add(task)

        result1 = store.get_all()
        result2 = store.get_all()

        assert result1 is not result2
        assert result1 == result2
