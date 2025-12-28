"""Unit tests for CLI module.

Tests CLI functions directly (not via subprocess) for coverage purposes.
"""

import argparse
from pathlib import Path
from unittest.mock import patch

import pytest

from todo_app import cli
from todo_app.cli import (
    cmd_add,
    cmd_complete,
    cmd_delete,
    cmd_incomplete,
    cmd_list,
    cmd_update,
    create_parser,
    display_error,
    display_success,
    get_service,
    main,
    truncate_title,
)
from todo_app.models import MultipleTasksFoundError
from todo_app.service import TaskService
from todo_app.storage import TaskStore


@pytest.fixture
def fresh_service(tmp_path: Path) -> TaskService:
    """Create a fresh TaskService with empty store for each test."""
    store = TaskStore(file_path=tmp_path / "test_tasks.json")
    service = TaskService(store)
    return service


@pytest.fixture
def service_with_task(fresh_service: TaskService) -> tuple[TaskService, str]:
    """Create a service with one task and return (service, task_id)."""
    task = fresh_service.create_task(title="Test task")
    return fresh_service, str(task.id)


class TestTruncateTitle:
    """Tests for the truncate_title helper function."""

    def test_short_title_unchanged(self) -> None:
        """Test that short titles are not modified."""
        assert truncate_title("Short", 30) == "Short"

    def test_title_at_max_length_unchanged(self) -> None:
        """Test that title at exactly max length is unchanged."""
        title = "x" * 30
        assert truncate_title(title, 30) == title

    def test_long_title_truncated_with_ellipsis(self) -> None:
        """Test that long titles are truncated with ellipsis."""
        title = "This is a very long title that exceeds the limit"
        result = truncate_title(title, 20)
        assert result == "This is a very lo..."
        assert len(result) == 20


class TestDisplayFunctions:
    """Tests for display helper functions."""

    def test_display_error_outputs_to_console(self) -> None:
        """Test that display_error writes to console."""
        with patch.object(cli.console, "print") as mock_print:
            display_error("Test error")
            mock_print.assert_called_once()

    def test_display_success_outputs_to_console(self) -> None:
        """Test that display_success writes to console."""
        with patch.object(cli.console, "print") as mock_print:
            display_success("Title", "Message")
            mock_print.assert_called_once()


class TestGetService:
    """Tests for get_service function."""

    def test_get_service_returns_task_service(self) -> None:
        """Test that get_service returns a TaskService instance."""
        service = get_service()
        assert isinstance(service, TaskService)


class TestCreateParser:
    """Tests for the argument parser creation."""

    def test_parser_has_version_option(self) -> None:
        """Test that parser includes --version option."""
        parser = create_parser()
        # This will exit, so we catch SystemExit
        with pytest.raises(SystemExit):
            parser.parse_args(["--version"])

    def test_parser_has_add_subcommand(self) -> None:
        """Test that parser includes add subcommand."""
        parser = create_parser()
        args = parser.parse_args(["add", "-t", "Test"])
        assert args.command == "add"
        assert args.title == "Test"

    def test_parser_has_list_subcommand(self) -> None:
        """Test that parser includes list subcommand."""
        parser = create_parser()
        args = parser.parse_args(["list"])
        assert args.command == "list"

    def test_parser_has_complete_subcommand(self) -> None:
        """Test that parser includes complete subcommand."""
        parser = create_parser()
        args = parser.parse_args(["complete", "12345678"])
        assert args.command == "complete"
        assert args.task_id == "12345678"

    def test_parser_has_incomplete_subcommand(self) -> None:
        """Test that parser includes incomplete subcommand."""
        parser = create_parser()
        args = parser.parse_args(["incomplete", "12345678"])
        assert args.command == "incomplete"
        assert args.task_id == "12345678"

    def test_parser_has_update_subcommand(self) -> None:
        """Test that parser includes update subcommand."""
        parser = create_parser()
        args = parser.parse_args(["update", "12345678", "-t", "New title"])
        assert args.command == "update"
        assert args.task_id == "12345678"
        assert args.title == "New title"

    def test_parser_has_delete_subcommand(self) -> None:
        """Test that parser includes delete subcommand."""
        parser = create_parser()
        args = parser.parse_args(["delete", "12345678"])
        assert args.command == "delete"
        assert args.task_id == "12345678"


class TestCmdAdd:
    """Tests for cmd_add function."""

    def test_cmd_add_creates_task(self, fresh_service: TaskService) -> None:
        """Test that cmd_add creates a task successfully."""
        with patch.object(cli, "_service", fresh_service):
            args = argparse.Namespace(title="New task", description="")
            with patch.object(cli.console, "print"):
                result = cmd_add(args)
            assert result == 0
            assert len(fresh_service.list_tasks()) == 1

    def test_cmd_add_with_description(self, fresh_service: TaskService) -> None:
        """Test that cmd_add accepts description."""
        with patch.object(cli, "_service", fresh_service):
            args = argparse.Namespace(title="Task", description="Details")
            with patch.object(cli.console, "print"):
                result = cmd_add(args)
            assert result == 0
            task = fresh_service.list_tasks()[0]
            assert task.description == "Details"

    def test_cmd_add_with_empty_title_fails(self, fresh_service: TaskService) -> None:
        """Test that cmd_add with empty title returns error."""
        with patch.object(cli, "_service", fresh_service):
            args = argparse.Namespace(title="   ", description="")
            with patch.object(cli.console, "print"):
                result = cmd_add(args)
            assert result == 1

    def test_cmd_add_with_title_too_long_fails(self, fresh_service: TaskService) -> None:
        """Test that cmd_add with title > 200 chars returns error."""
        with patch.object(cli, "_service", fresh_service):
            args = argparse.Namespace(title="x" * 201, description="")
            with patch.object(cli.console, "print"):
                result = cmd_add(args)
            assert result == 1


class TestCmdList:
    """Tests for cmd_list function."""

    def test_cmd_list_empty_shows_no_tasks(self, fresh_service: TaskService) -> None:
        """Test that cmd_list shows message when no tasks."""
        with patch.object(cli, "_service", fresh_service):
            args = argparse.Namespace()
            with patch.object(cli.console, "print"):
                result = cmd_list(args)
            assert result == 0

    def test_cmd_list_with_tasks_shows_table(
        self, service_with_task: tuple[TaskService, str]
    ) -> None:
        """Test that cmd_list shows table when tasks exist."""
        service, _ = service_with_task
        with patch.object(cli, "_service", service):
            args = argparse.Namespace()
            with patch.object(cli.console, "print"):
                result = cmd_list(args)
            assert result == 0


class TestCmdComplete:
    """Tests for cmd_complete function."""

    def test_cmd_complete_with_valid_id(self, service_with_task: tuple[TaskService, str]) -> None:
        """Test that cmd_complete marks task as done."""
        service, task_id = service_with_task
        with patch.object(cli, "_service", service):
            args = argparse.Namespace(task_id=task_id[:8])
            with patch.object(cli.console, "print"):
                result = cmd_complete(args)
            assert result == 0
            task = service.get_task(task_id)
            assert task.completed is True

    def test_cmd_complete_with_short_id_fails(self, fresh_service: TaskService) -> None:
        """Test that cmd_complete with short ID returns error."""
        with patch.object(cli, "_service", fresh_service):
            args = argparse.Namespace(task_id="1234567")
            with patch.object(cli.console, "print"):
                result = cmd_complete(args)
            assert result == 1

    def test_cmd_complete_not_found_fails(self, fresh_service: TaskService) -> None:
        """Test that cmd_complete with nonexistent ID returns error."""
        with patch.object(cli, "_service", fresh_service):
            args = argparse.Namespace(task_id="00000000")
            with patch.object(cli.console, "print"):
                result = cmd_complete(args)
            assert result == 1

    def test_cmd_complete_multiple_matches_fails(
        self, fresh_service: TaskService
    ) -> None:
        """Test that cmd_complete with ambiguous ID returns error."""
        # Create two tasks to set up mock scenario
        fresh_service.create_task(title="Task 1")
        fresh_service.create_task(title="Task 2")

        # Mock to ensure collision scenario
        with patch.object(cli, "_service", fresh_service):
            # Mock the toggle to raise MultipleTasksFoundError
            error = MultipleTasksFoundError("Multiple matches")
            with patch.object(fresh_service, "toggle_complete", side_effect=error):
                args = argparse.Namespace(task_id="00000000")
                with patch.object(cli.console, "print"):
                    result = cmd_complete(args)
                assert result == 1


class TestCmdIncomplete:
    """Tests for cmd_incomplete function."""

    def test_cmd_incomplete_with_valid_id(self, service_with_task: tuple[TaskService, str]) -> None:
        """Test that cmd_incomplete marks task as pending."""
        service, task_id = service_with_task
        # First complete the task
        service.toggle_complete(task_id)
        with patch.object(cli, "_service", service):
            args = argparse.Namespace(task_id=task_id[:8])
            with patch.object(cli.console, "print"):
                result = cmd_incomplete(args)
            assert result == 0
            task = service.get_task(task_id)
            assert task.completed is False

    def test_cmd_incomplete_with_short_id_fails(self, fresh_service: TaskService) -> None:
        """Test that cmd_incomplete with short ID returns error."""
        with patch.object(cli, "_service", fresh_service):
            args = argparse.Namespace(task_id="1234567")
            with patch.object(cli.console, "print"):
                result = cmd_incomplete(args)
            assert result == 1

    def test_cmd_incomplete_not_found_fails(self, fresh_service: TaskService) -> None:
        """Test that cmd_incomplete with nonexistent ID returns error."""
        with patch.object(cli, "_service", fresh_service):
            args = argparse.Namespace(task_id="00000000")
            with patch.object(cli.console, "print"):
                result = cmd_incomplete(args)
            assert result == 1

    def test_cmd_incomplete_multiple_matches_fails(
        self, fresh_service: TaskService
    ) -> None:
        """Test that cmd_incomplete with ambiguous ID returns error."""
        with patch.object(cli, "_service", fresh_service):
            error = MultipleTasksFoundError("Multiple matches")
            with patch.object(fresh_service, "get_task", side_effect=error):
                args = argparse.Namespace(task_id="00000000")
                with patch.object(cli.console, "print"):
                    result = cmd_incomplete(args)
                assert result == 1


class TestCmdUpdate:
    """Tests for cmd_update function."""

    def test_cmd_update_title(self, service_with_task: tuple[TaskService, str]) -> None:
        """Test that cmd_update changes title."""
        service, task_id = service_with_task
        with patch.object(cli, "_service", service):
            args = argparse.Namespace(task_id=task_id[:8], title="Updated", description=None)
            with patch.object(cli.console, "print"):
                result = cmd_update(args)
            assert result == 0
            task = service.get_task(task_id)
            assert task.title == "Updated"

    def test_cmd_update_description(self, service_with_task: tuple[TaskService, str]) -> None:
        """Test that cmd_update changes description."""
        service, task_id = service_with_task
        with patch.object(cli, "_service", service):
            args = argparse.Namespace(task_id=task_id[:8], title=None, description="New desc")
            with patch.object(cli.console, "print"):
                result = cmd_update(args)
            assert result == 0
            task = service.get_task(task_id)
            assert task.description == "New desc"

    def test_cmd_update_without_changes_fails(self, fresh_service: TaskService) -> None:
        """Test that cmd_update without title or description fails."""
        with patch.object(cli, "_service", fresh_service):
            args = argparse.Namespace(task_id="12345678", title=None, description=None)
            with patch.object(cli.console, "print"):
                result = cmd_update(args)
            assert result == 1

    def test_cmd_update_with_short_id_fails(self, fresh_service: TaskService) -> None:
        """Test that cmd_update with short ID returns error."""
        with patch.object(cli, "_service", fresh_service):
            args = argparse.Namespace(task_id="1234567", title="New", description=None)
            with patch.object(cli.console, "print"):
                result = cmd_update(args)
            assert result == 1

    def test_cmd_update_not_found_fails(self, fresh_service: TaskService) -> None:
        """Test that cmd_update with nonexistent ID returns error."""
        with patch.object(cli, "_service", fresh_service):
            args = argparse.Namespace(task_id="00000000", title="New", description=None)
            with patch.object(cli.console, "print"):
                result = cmd_update(args)
            assert result == 1

    def test_cmd_update_multiple_matches_fails(
        self, fresh_service: TaskService
    ) -> None:
        """Test that cmd_update with ambiguous ID returns error."""
        with patch.object(cli, "_service", fresh_service):
            error = MultipleTasksFoundError("Multiple matches")
            with patch.object(fresh_service, "update_task", side_effect=error):
                args = argparse.Namespace(task_id="00000000", title="New", description=None)
                with patch.object(cli.console, "print"):
                    result = cmd_update(args)
                assert result == 1

    def test_cmd_update_validation_error_handling(
        self, service_with_task: tuple[TaskService, str]
    ) -> None:
        """Test that cmd_update handles validation errors from service."""
        from pydantic import ValidationError as PydanticValidationError
        service, task_id = service_with_task
        with patch.object(cli, "_service", service):
            # Mock to raise ValidationError with correct Pydantic v2 format
            mock_error = PydanticValidationError.from_exception_data(
                "Task",
                [
                    {
                        "type": "string_too_short",
                        "loc": ("title",),
                        "msg": "String should have at least 1 character",
                        "input": "",
                        "ctx": {"min_length": 1},
                    }
                ],
            )
            with patch.object(service, "update_task", side_effect=mock_error):
                args = argparse.Namespace(
                    task_id=task_id[:8], title="", description=None
                )
                with patch.object(cli.console, "print"):
                    result = cmd_update(args)
                assert result == 1


class TestCmdDelete:
    """Tests for cmd_delete function."""

    def test_cmd_delete_removes_task(self, service_with_task: tuple[TaskService, str]) -> None:
        """Test that cmd_delete removes task."""
        service, task_id = service_with_task
        with patch.object(cli, "_service", service):
            args = argparse.Namespace(task_id=task_id[:8])
            with patch.object(cli.console, "print"):
                result = cmd_delete(args)
            assert result == 0
            assert len(service.list_tasks()) == 0

    def test_cmd_delete_with_short_id_fails(self, fresh_service: TaskService) -> None:
        """Test that cmd_delete with short ID returns error."""
        with patch.object(cli, "_service", fresh_service):
            args = argparse.Namespace(task_id="1234567")
            with patch.object(cli.console, "print"):
                result = cmd_delete(args)
            assert result == 1

    def test_cmd_delete_not_found_fails(self, fresh_service: TaskService) -> None:
        """Test that cmd_delete with nonexistent ID returns error."""
        with patch.object(cli, "_service", fresh_service):
            args = argparse.Namespace(task_id="00000000")
            with patch.object(cli.console, "print"):
                result = cmd_delete(args)
            assert result == 1

    def test_cmd_delete_multiple_matches_fails(
        self, fresh_service: TaskService
    ) -> None:
        """Test that cmd_delete with ambiguous ID returns error."""
        with patch.object(cli, "_service", fresh_service):
            error = MultipleTasksFoundError("Multiple matches")
            with patch.object(fresh_service, "get_task", side_effect=error):
                args = argparse.Namespace(task_id="00000000")
                with patch.object(cli.console, "print"):
                    result = cmd_delete(args)
                assert result == 1


class TestMain:
    """Tests for main entry point."""

    def test_main_no_command_shows_help(self) -> None:
        """Test that main with no command shows help."""
        with patch.object(cli.console, "print"):
            result = main([])
        assert result == 0

    def test_main_add_command(self, fresh_service: TaskService) -> None:
        """Test that main routes to add command."""
        with patch.object(cli, "_service", fresh_service):
            with patch.object(cli.console, "print"):
                result = main(["add", "-t", "Test task"])
            assert result == 0

    def test_main_list_command(self, fresh_service: TaskService) -> None:
        """Test that main routes to list command."""
        with patch.object(cli, "_service", fresh_service):
            with patch.object(cli.console, "print"):
                result = main(["list"])
            assert result == 0
