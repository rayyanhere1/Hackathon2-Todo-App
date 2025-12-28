# Todo App

A professional CLI task manager for Phase I of the Evolution of Todo Hackathon.

## Features

- Add tasks with title and optional description
- View all tasks in a beautiful formatted table
- Mark tasks as complete or incomplete
- Delete tasks using partial ID matching
- Update task details

## Installation

```bash
# Create virtual environment
uv venv --python 3.13

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install with dev dependencies
uv pip install -e ".[dev]"
```

## Usage

```bash
# Add a task
python -m todo_app add --title "Buy groceries"

# List all tasks
python -m todo_app list

# Complete a task (using partial ID)
python -m todo_app complete a1b2c3d4

# Delete a task
python -m todo_app delete a1b2c3d4
```

## Development

```bash
# Run tests
pytest

# Run with coverage
pytest --cov=src/todo_app

# Type checking
mypy src/todo_app

# Linting
ruff check src/todo_app tests
```

## License

MIT
