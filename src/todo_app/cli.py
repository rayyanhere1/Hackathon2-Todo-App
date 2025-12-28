"""Command-line interface for the Todo App.

This module provides the CLI using argparse for command parsing
and rich for formatted console output.
"""

import argparse
import sys
from collections.abc import Callable

from pydantic import ValidationError
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from todo_app import __version__
from todo_app.models import (
    MultipleTasksFoundError,
    PartialIdTooShortError,
    TaskNotFoundError,
)
from todo_app.service import TaskService
from todo_app.storage import TaskStore

# Global console for rich output
console = Console()

# Global service instance (persists to tasks.json)
_store = TaskStore()
_service = TaskService(_store)


def get_service() -> TaskService:
    """Get the global TaskService instance.

    Returns:
        The singleton TaskService instance.
    """
    return _service


def display_error(message: str) -> None:
    """Display an error message in a red-bordered panel.

    Args:
        message: The error message to display.
    """
    console.print(Panel(f"[red]Error: {message}[/red]", border_style="red"))


def display_success(title: str, message: str) -> None:
    """Display a success message in a green-bordered panel.

    Args:
        title: The panel title.
        message: The success message body.
    """
    console.print(Panel(f"{title}\n\n{message}", border_style="green"))


def truncate_title(title: str, max_length: int = 30) -> str:
    """Truncate a title to max_length with ellipsis if needed.

    Args:
        title: The title to truncate.
        max_length: Maximum length before truncation.

    Returns:
        Truncated title with "..." suffix if needed.
    """
    if len(title) <= max_length:
        return title
    return title[: max_length - 3] + "..."


def cmd_add(args: argparse.Namespace) -> int:
    """Handle the 'add' command.

    Args:
        args: Parsed command-line arguments.

    Returns:
        Exit code (0 for success, 1 for error).
    """
    service = get_service()

    try:
        task = service.create_task(
            title=args.title,
            description=args.description or "",
        )
        display_success(
            "Task created successfully",
            f"ID: {task.id}\nTitle: {task.title}",
        )
        return 0
    except ValidationError as e:
        # Extract user-friendly error message
        errors = e.errors()
        if errors:
            error_msg = errors[0].get("msg", "Validation failed")
            if "title" in str(errors[0].get("loc", "")):
                if "at least 1" in error_msg.lower() or "empty" in error_msg.lower():
                    display_error("Title cannot be empty")
                elif "at most 200" in error_msg.lower() or "200" in error_msg:
                    display_error("Title must be 200 characters or less")
                else:
                    display_error(f"Invalid title: {error_msg}")
            else:
                display_error(error_msg)
        else:
            display_error("Validation failed")
        return 1


def cmd_list(args: argparse.Namespace) -> int:
    """Handle the 'list' command.

    Args:
        args: Parsed command-line arguments.

    Returns:
        Exit code (0 for success).
    """
    service = get_service()
    tasks = service.list_tasks()

    if not tasks:
        console.print(
            Panel(
                'No tasks found. Add one with: todo add --title "Your task"',
                border_style="blue",
            )
        )
        return 0

    table = Table(title="Tasks")
    table.add_column("ID", style="cyan", no_wrap=True)
    table.add_column("Title", style="white")
    table.add_column("Status", justify="center")
    table.add_column("Created", style="dim")

    for task in tasks:
        # Format ID (first 8 characters)
        task_id = task.id.hex[:8]

        # Format title (truncated)
        title = truncate_title(task.title)

        # Format status with color
        if task.completed:
            status = "[green]Done[/green]"
        else:
            status = "[yellow]Pending[/yellow]"

        # Format timestamp
        created = task.created_at.strftime("%Y-%m-%d %H:%M")

        table.add_row(task_id, title, status, created)

    console.print(table)
    return 0


def cmd_complete(args: argparse.Namespace) -> int:
    """Handle the 'complete' command.

    Args:
        args: Parsed command-line arguments.

    Returns:
        Exit code (0 for success, 1 for error).
    """
    service = get_service()

    try:
        task = service.toggle_complete(args.task_id)
        if task.completed:
            display_success(
                "Task marked as complete",
                f"Title: {task.title}",
            )
        else:
            # Task was already complete, now incomplete
            display_success(
                "Task marked as complete",
                f"Title: {task.title}",
            )
        return 0
    except PartialIdTooShortError:
        display_error("Task ID must be at least 8 characters")
        return 1
    except TaskNotFoundError:
        display_error(f"No task found matching '{args.task_id}'")
        return 1
    except MultipleTasksFoundError:
        display_error(
            f"Multiple tasks match '{args.task_id}'. Please provide more characters."
        )
        return 1


def cmd_incomplete(args: argparse.Namespace) -> int:
    """Handle the 'incomplete' command.

    Args:
        args: Parsed command-line arguments.

    Returns:
        Exit code (0 for success, 1 for error).
    """
    service = get_service()

    try:
        # First check if task exists and get current state
        task = service.get_task(args.task_id)
        if task.completed:
            # Toggle to incomplete
            task = service.toggle_complete(args.task_id)
        display_success(
            "Task marked as incomplete",
            f"Title: {task.title}",
        )
        return 0
    except PartialIdTooShortError:
        display_error("Task ID must be at least 8 characters")
        return 1
    except TaskNotFoundError:
        display_error(f"No task found matching '{args.task_id}'")
        return 1
    except MultipleTasksFoundError:
        display_error(
            f"Multiple tasks match '{args.task_id}'. Please provide more characters."
        )
        return 1


def cmd_update(args: argparse.Namespace) -> int:
    """Handle the 'update' command.

    Args:
        args: Parsed command-line arguments.

    Returns:
        Exit code (0 for success, 1 for error).
    """
    service = get_service()

    # Check that at least one update is provided
    if args.title is None and args.description is None:
        display_error("Provide --title or --description to update")
        return 1

    try:
        task = service.update_task(
            task_id=args.task_id,
            title=args.title,
            description=args.description,
        )
        display_success(
            "Task updated successfully",
            f"Title: {task.title}",
        )
        return 0
    except PartialIdTooShortError:
        display_error("Task ID must be at least 8 characters")
        return 1
    except TaskNotFoundError:
        display_error(f"No task found matching '{args.task_id}'")
        return 1
    except MultipleTasksFoundError:
        display_error(
            f"Multiple tasks match '{args.task_id}'. Please provide more characters."
        )
        return 1
    except ValidationError as e:
        errors = e.errors()
        if errors:
            error_msg = errors[0].get("msg", "Validation failed")
            if "title" in str(errors[0].get("loc", "")):
                if "at least 1" in error_msg.lower() or "empty" in error_msg.lower():
                    display_error("Title cannot be empty")
                elif "at most 200" in error_msg.lower() or "200" in error_msg:
                    display_error("Title must be 200 characters or less")
                else:
                    display_error(f"Invalid title: {error_msg}")
            else:
                display_error(error_msg)
        else:
            display_error("Validation failed")
        return 1


def cmd_delete(args: argparse.Namespace) -> int:
    """Handle the 'delete' command.

    Args:
        args: Parsed command-line arguments.

    Returns:
        Exit code (0 for success, 1 for error).
    """
    service = get_service()

    try:
        # Get task info before deletion
        task = service.get_task(args.task_id)
        task_title = task.title

        service.delete_task(args.task_id)
        display_success(
            "Task deleted successfully",
            f"Title: {task_title}",
        )
        return 0
    except PartialIdTooShortError:
        display_error("Task ID must be at least 8 characters")
        return 1
    except TaskNotFoundError:
        display_error(f"No task found matching '{args.task_id}'")
        return 1
    except MultipleTasksFoundError:
        display_error(
            f"Multiple tasks match '{args.task_id}'. Please provide more characters."
        )
        return 1


def create_parser() -> argparse.ArgumentParser:
    """Create the argument parser for the CLI.

    Returns:
        Configured ArgumentParser instance.
    """
    parser = argparse.ArgumentParser(
        prog="todo",
        description="A professional CLI task manager",
    )
    parser.add_argument(
        "--version",
        "-V",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument(
        "--title",
        "-t",
        required=True,
        help="Task title (1-200 characters)",
    )
    add_parser.add_argument(
        "--description",
        "-d",
        default="",
        help="Task description (optional)",
    )
    add_parser.set_defaults(func=cmd_add)

    # list command
    list_parser = subparsers.add_parser("list", help="List all tasks")
    list_parser.set_defaults(func=cmd_list)

    # complete command
    complete_parser = subparsers.add_parser("complete", help="Mark a task as complete")
    complete_parser.add_argument(
        "task_id",
        help="Task ID (full UUID or partial, min 8 chars)",
    )
    complete_parser.set_defaults(func=cmd_complete)

    # incomplete command
    incomplete_parser = subparsers.add_parser(
        "incomplete", help="Mark a task as incomplete"
    )
    incomplete_parser.add_argument(
        "task_id",
        help="Task ID (full UUID or partial, min 8 chars)",
    )
    incomplete_parser.set_defaults(func=cmd_incomplete)

    # update command
    update_parser = subparsers.add_parser("update", help="Update a task")
    update_parser.add_argument(
        "task_id",
        help="Task ID (full UUID or partial, min 8 chars)",
    )
    update_parser.add_argument(
        "--title",
        "-t",
        help="New title (1-200 characters)",
    )
    update_parser.add_argument(
        "--description",
        "-d",
        help="New description (use empty string to clear)",
    )
    update_parser.set_defaults(func=cmd_update)

    # delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument(
        "task_id",
        help="Task ID (full UUID or partial, min 8 chars)",
    )
    delete_parser.set_defaults(func=cmd_delete)

    return parser


def main(args: list[str] | None = None) -> int:
    """Main entry point for the CLI.

    Args:
        args: Command-line arguments (defaults to sys.argv[1:]).

    Returns:
        Exit code (0 for success, 1-2 for errors).
    """
    parser = create_parser()
    parsed_args = parser.parse_args(args)

    if parsed_args.command is None:
        parser.print_help()
        return 0

    if hasattr(parsed_args, "func"):
        func: Callable[[argparse.Namespace], int] = parsed_args.func
        return func(parsed_args)

    return 0


if __name__ == "__main__":
    sys.exit(main())
