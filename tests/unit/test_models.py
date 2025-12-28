"""Unit tests for Todo App data models.

Tests the Task Pydantic model and custom exceptions.
TDD: These tests are written FIRST before implementation.
"""

from datetime import UTC, datetime
from uuid import UUID

import pytest
from pydantic import ValidationError

from todo_app.models import (
    MultipleTasksFoundError,
    PartialIdTooShortError,
    Task,
    TaskError,
    TaskNotFoundError,
)


class TestTaskModel:
    """Tests for the Task Pydantic model."""

    def test_task_creation_with_title_only(self, valid_title: str) -> None:
        """Test creating a task with only a title.

        Args:
            valid_title: A valid task title fixture.
        """
        task = Task(title=valid_title)

        assert task.title == valid_title
        assert task.description == ""
        assert task.completed is False
        assert isinstance(task.id, UUID)
        assert isinstance(task.created_at, datetime)
        assert isinstance(task.updated_at, datetime)

    def test_task_creation_with_all_fields(
        self,
        sample_uuid: UUID,
        valid_title: str,
        valid_description: str,
        sample_timestamp: datetime,
    ) -> None:
        """Test creating a task with all fields specified.

        Args:
            sample_uuid: A fixed UUID fixture.
            valid_title: A valid task title fixture.
            valid_description: A valid description fixture.
            sample_timestamp: A fixed timestamp fixture.
        """
        task = Task(
            id=sample_uuid,
            title=valid_title,
            description=valid_description,
            completed=True,
            created_at=sample_timestamp,
            updated_at=sample_timestamp,
        )

        assert task.id == sample_uuid
        assert task.title == valid_title
        assert task.description == valid_description
        assert task.completed is True
        assert task.created_at == sample_timestamp
        assert task.updated_at == sample_timestamp

    def test_task_generates_uuid_automatically(self, valid_title: str) -> None:
        """Test that UUID is auto-generated when not provided.

        Args:
            valid_title: A valid task title fixture.
        """
        task1 = Task(title=valid_title)
        task2 = Task(title=valid_title)

        assert task1.id != task2.id
        assert isinstance(task1.id, UUID)
        assert isinstance(task2.id, UUID)

    def test_task_timestamps_default_to_utc_now(self, valid_title: str) -> None:
        """Test that timestamps default to current UTC time.

        Args:
            valid_title: A valid task title fixture.
        """
        before = datetime.now(UTC)
        task = Task(title=valid_title)
        after = datetime.now(UTC)

        assert before <= task.created_at <= after
        assert before <= task.updated_at <= after
        assert task.created_at.tzinfo == UTC
        assert task.updated_at.tzinfo == UTC

    def test_task_completed_defaults_to_false(self, valid_title: str) -> None:
        """Test that completed status defaults to False (pending).

        Args:
            valid_title: A valid task title fixture.
        """
        task = Task(title=valid_title)
        assert task.completed is False


class TestTaskTitleValidation:
    """Tests for Task title validation rules."""

    def test_empty_title_raises_validation_error(self) -> None:
        """Test that empty title raises ValidationError."""
        with pytest.raises(ValidationError) as exc_info:
            Task(title="")

        errors = exc_info.value.errors()
        assert len(errors) == 1
        assert errors[0]["loc"] == ("title",)

    def test_whitespace_only_title_raises_validation_error(self) -> None:
        """Test that whitespace-only title raises ValidationError."""
        with pytest.raises(ValidationError) as exc_info:
            Task(title="   ")

        errors = exc_info.value.errors()
        assert len(errors) == 1
        assert errors[0]["loc"] == ("title",)

    def test_title_exceeding_max_length_raises_validation_error(
        self, long_title: str
    ) -> None:
        """Test that title > 200 chars raises ValidationError.

        Args:
            long_title: A title exceeding 200 characters.
        """
        with pytest.raises(ValidationError) as exc_info:
            Task(title=long_title)

        errors = exc_info.value.errors()
        assert len(errors) == 1
        assert errors[0]["loc"] == ("title",)

    def test_title_at_max_length_is_valid(self, max_length_title: str) -> None:
        """Test that title of exactly 200 chars is valid.

        Args:
            max_length_title: A title of exactly 200 characters.
        """
        task = Task(title=max_length_title)
        assert len(task.title) == 200

    def test_title_with_single_character_is_valid(self) -> None:
        """Test that single character title is valid."""
        task = Task(title="A")
        assert task.title == "A"

    def test_title_with_unicode_characters_is_valid(self) -> None:
        """Test that Unicode characters in title are valid."""
        unicode_title = "Buy groceries:"
        task = Task(title=unicode_title)
        assert task.title == unicode_title

    def test_title_whitespace_is_stripped(self) -> None:
        """Test that leading/trailing whitespace is stripped from title."""
        task = Task(title="  Buy groceries  ")
        assert task.title == "Buy groceries"


class TestCustomExceptions:
    """Tests for custom exception classes."""

    def test_task_error_is_base_exception(self) -> None:
        """Test TaskError is the base exception class."""
        error = TaskError("Base error")
        assert isinstance(error, Exception)
        assert str(error) == "Base error"

    def test_task_not_found_error_inherits_from_task_error(self) -> None:
        """Test TaskNotFoundError inherits from TaskError."""
        error = TaskNotFoundError("Task not found")
        assert isinstance(error, TaskError)
        assert isinstance(error, Exception)
        assert str(error) == "Task not found"

    def test_multiple_tasks_found_error_inherits_from_task_error(self) -> None:
        """Test MultipleTasksFoundError inherits from TaskError."""
        error = MultipleTasksFoundError("Multiple tasks match")
        assert isinstance(error, TaskError)
        assert isinstance(error, Exception)
        assert str(error) == "Multiple tasks match"

    def test_partial_id_too_short_error_inherits_from_task_error(self) -> None:
        """Test PartialIdTooShortError inherits from TaskError."""
        error = PartialIdTooShortError("ID too short")
        assert isinstance(error, TaskError)
        assert isinstance(error, Exception)
        assert str(error) == "ID too short"


class TestTaskMutability:
    """Tests for Task model mutability (updates)."""

    def test_task_title_can_be_updated(self, valid_title: str) -> None:
        """Test that task title can be modified.

        Args:
            valid_title: A valid task title fixture.
        """
        task = Task(title=valid_title)
        task.title = "Updated title"
        assert task.title == "Updated title"

    def test_task_description_can_be_updated(self, valid_title: str) -> None:
        """Test that task description can be modified.

        Args:
            valid_title: A valid task title fixture.
        """
        task = Task(title=valid_title)
        task.description = "New description"
        assert task.description == "New description"

    def test_task_completed_can_be_toggled(self, valid_title: str) -> None:
        """Test that task completed status can be toggled.

        Args:
            valid_title: A valid task title fixture.
        """
        task = Task(title=valid_title)
        assert task.completed is False

        task.completed = True
        assert task.completed is True

        task.completed = False
        assert task.completed is False

    def test_task_updated_at_can_be_modified(
        self, valid_title: str, sample_timestamp: datetime
    ) -> None:
        """Test that updated_at timestamp can be modified.

        Args:
            valid_title: A valid task title fixture.
            sample_timestamp: A fixed timestamp fixture.
        """
        task = Task(title=valid_title)
        task.updated_at = sample_timestamp
        assert task.updated_at == sample_timestamp
