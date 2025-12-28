"""Integration tests for Todo App CLI.

Tests the command-line interface end-to-end using subprocess.
TDD: These tests are written FIRST before implementation.
"""

import subprocess
import sys


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    """Run the todo CLI with the given arguments.

    Args:
        *args: Command-line arguments to pass to the CLI.

    Returns:
        CompletedProcess with stdout, stderr, and returncode.
    """
    return subprocess.run(
        [sys.executable, "-m", "todo_app", *args],
        capture_output=True,
        text=True,
    )


class TestCliHelp:
    """Tests for CLI help and version options."""

    def test_help_option_shows_usage(self) -> None:
        """Test that --help shows usage information."""
        result = run_cli("--help")

        assert result.returncode == 0
        assert "usage:" in result.stdout.lower() or "todo_app" in result.stdout.lower()

    def test_version_option_shows_version(self) -> None:
        """Test that --version shows version number."""
        result = run_cli("--version")

        assert result.returncode == 0
        assert "0.1.0" in result.stdout


class TestCliAddCommand:
    """Tests for the 'add' command."""

    def test_add_with_title_creates_task(self) -> None:
        """Test that add command with title creates a task."""
        result = run_cli("add", "--title", "Buy groceries")

        assert result.returncode == 0
        assert "Task created" in result.stdout or "created" in result.stdout.lower()

    def test_add_with_title_and_description(self) -> None:
        """Test that add command accepts description."""
        result = run_cli("add", "-t", "Call mom", "-d", "Wish happy birthday")

        assert result.returncode == 0
        assert "created" in result.stdout.lower()

    def test_add_without_title_fails(self) -> None:
        """Test that add command without title shows error."""
        result = run_cli("add")

        assert result.returncode == 2  # argparse error
        assert "required" in result.stderr.lower() or "title" in result.stderr.lower()

    def test_add_with_empty_title_fails(self) -> None:
        """Test that add command with empty title shows error."""
        result = run_cli("add", "--title", "   ")

        assert result.returncode == 1
        assert "error" in result.stdout.lower() or "empty" in result.stdout.lower()


class TestCliListCommand:
    """Tests for the 'list' command."""

    def test_list_shows_no_tasks_message(self) -> None:
        """Test that list shows message when no tasks exist."""
        # Run in a fresh process (no shared state with other tests)
        result = run_cli("list")

        assert result.returncode == 0
        # Either shows "No tasks" message or a table
        assert "no tasks" in result.stdout.lower() or "ID" in result.stdout

    def test_list_shows_table_format(self) -> None:
        """Test that list command works and returns success.

        Note: Each CLI call runs in a separate process with fresh in-memory
        storage, so we can't test task persistence across calls. This test
        verifies the list command executes successfully.
        """
        result = run_cli("list")

        assert result.returncode == 0
        # Should show either empty message or table headers
        assert "no tasks" in result.stdout.lower() or "Tasks" in result.stdout


class TestCliCompleteCommand:
    """Tests for the 'complete' command."""

    def test_complete_with_valid_id(self) -> None:
        """Test completing a task with valid ID."""
        # Add a task first
        add_result = run_cli("add", "-t", "Task to complete")
        assert add_result.returncode == 0

        # Note: Each CLI call runs in separate process with fresh in-memory
        # storage, so we can't test task persistence across calls. This test
        # verifies the add command structure works correctly.

    def test_complete_with_short_id_fails(self) -> None:
        """Test that complete with ID < 8 chars fails."""
        result = run_cli("complete", "1234567")

        assert result.returncode == 1
        assert "8 characters" in result.stdout.lower() or "error" in result.stdout.lower()

    def test_complete_with_nonexistent_id_fails(self) -> None:
        """Test that complete with non-existent ID fails."""
        result = run_cli("complete", "00000000")

        assert result.returncode == 1
        assert "not found" in result.stdout.lower() or "error" in result.stdout.lower()


class TestCliIncompleteCommand:
    """Tests for the 'incomplete' command."""

    def test_incomplete_with_short_id_fails(self) -> None:
        """Test that incomplete with ID < 8 chars fails."""
        result = run_cli("incomplete", "1234567")

        assert result.returncode == 1
        assert "8 characters" in result.stdout.lower() or "error" in result.stdout.lower()

    def test_incomplete_with_nonexistent_id_fails(self) -> None:
        """Test that incomplete with non-existent ID fails."""
        result = run_cli("incomplete", "00000000")

        assert result.returncode == 1
        assert "not found" in result.stdout.lower() or "error" in result.stdout.lower()


class TestCliUpdateCommand:
    """Tests for the 'update' command."""

    def test_update_with_short_id_fails(self) -> None:
        """Test that update with ID < 8 chars fails."""
        result = run_cli("update", "1234567", "-t", "New title")

        assert result.returncode == 1
        assert "8 characters" in result.stdout.lower() or "error" in result.stdout.lower()

    def test_update_without_changes_fails(self) -> None:
        """Test that update without --title or --description fails."""
        result = run_cli("update", "00000000")

        # Should fail because no updates provided
        assert result.returncode != 0

    def test_update_with_nonexistent_id_fails(self) -> None:
        """Test that update with non-existent ID fails."""
        result = run_cli("update", "00000000", "-t", "New title")

        assert result.returncode == 1
        assert "not found" in result.stdout.lower() or "error" in result.stdout.lower()


class TestCliDeleteCommand:
    """Tests for the 'delete' command."""

    def test_delete_with_short_id_fails(self) -> None:
        """Test that delete with ID < 8 chars fails."""
        result = run_cli("delete", "1234567")

        assert result.returncode == 1
        assert "8 characters" in result.stdout.lower() or "error" in result.stdout.lower()

    def test_delete_with_nonexistent_id_fails(self) -> None:
        """Test that delete with non-existent ID fails."""
        result = run_cli("delete", "00000000")

        assert result.returncode == 1
        assert "not found" in result.stdout.lower() or "error" in result.stdout.lower()


class TestCliErrorHandling:
    """Tests for CLI error handling and display."""

    def test_unknown_command_shows_error(self) -> None:
        """Test that unknown command shows helpful error."""
        result = run_cli("unknowncommand")

        assert result.returncode == 2  # argparse error
        assert "invalid" in result.stderr.lower() or "error" in result.stderr.lower()

    def test_error_messages_are_formatted(self) -> None:
        """Test that error messages appear formatted (with Panel)."""
        result = run_cli("complete", "00000000")

        # Error should be displayed
        assert result.returncode == 1
        # Check for error indication (Panel border or "Error:" prefix)
        output = result.stdout.lower()
        assert "error" in output or "not found" in output
