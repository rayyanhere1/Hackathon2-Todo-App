# Quickstart: Phase I Core Todo Logic & CLI

**Feature**: 001-core-todo-cli
**Date**: 2025-12-28

## Prerequisites

- Python 3.13 or higher
- uv package manager

## Installation

### 1. Clone and Setup Environment

```bash
# Navigate to project directory
cd "Todo App"

# Create virtual environment with uv
uv venv --python 3.13

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
```

### 2. Install Dependencies

```bash
# Install project in development mode
uv pip install -e ".[dev]"
```

### 3. Verify Installation

```bash
# Check version
python -m todo_app --version

# Expected output:
# todo_app 0.1.0
```

## Basic Usage

### Add a Task

```bash
# Simple task
python -m todo_app add --title "Buy groceries"

# Task with description
python -m todo_app add --title "Call mom" --description "Wish her happy birthday"

# Short form
python -m todo_app add -t "Review PR" -d "Check the authentication changes"
```

### List All Tasks

```bash
python -m todo_app list
```

Example output:
```
┌──────────┬───────────────────────────────┬──────────┬─────────────────────┐
│ ID       │ Title                         │ Status   │ Created             │
├──────────┼───────────────────────────────┼──────────┼─────────────────────┤
│ a1b2c3d4 │ Buy groceries                 │ Pending  │ 2025-12-28 10:30    │
│ b2c3d4e5 │ Call mom                      │ Pending  │ 2025-12-28 10:31    │
│ c3d4e5f6 │ Review PR                     │ Pending  │ 2025-12-28 10:32    │
└──────────┴───────────────────────────────┴──────────┴─────────────────────┘
```

### Complete a Task

```bash
# Using partial ID (first 8 characters)
python -m todo_app complete a1b2c3d4

# Using full UUID
python -m todo_app complete a1b2c3d4-e5f6-4789-abcd-ef0123456789
```

### Mark Task as Incomplete

```bash
python -m todo_app incomplete a1b2c3d4
```

### Update a Task

```bash
# Update title
python -m todo_app update a1b2c3d4 --title "Buy groceries and milk"

# Update description
python -m todo_app update a1b2c3d4 --description "Don't forget the eggs"

# Update both
python -m todo_app update a1b2c3d4 -t "Shopping" -d "Weekly grocery run"

# Clear description
python -m todo_app update a1b2c3d4 --description ""
```

### Delete a Task

```bash
python -m todo_app delete a1b2c3d4
```

## Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src/todo_app --cov-report=term-missing

# Run specific test file
pytest tests/unit/test_service.py

# Run tests matching a pattern
pytest -k "test_add"
```

## Development Commands

### Type Checking

```bash
mypy src/todo_app
```

### Linting

```bash
ruff check src/todo_app tests
ruff format src/todo_app tests
```

## Project Structure

```
Todo App/
├── src/
│   └── todo_app/
│       ├── __init__.py      # Package info
│       ├── models.py        # Task model
│       ├── storage.py       # TaskStore
│       ├── service.py       # TaskService
│       └── cli.py           # CLI entry point
├── tests/
│   ├── unit/
│   │   ├── test_models.py
│   │   ├── test_storage.py
│   │   └── test_service.py
│   └── integration/
│       └── test_cli.py
├── pyproject.toml           # Project config
└── specs/                   # Feature specs
```

## Common Issues

### "Module not found" Error

Ensure you've installed the package in development mode:
```bash
uv pip install -e ".[dev]"
```

### Partial ID Too Short

Task IDs must be at least 8 characters:
```bash
# Wrong - too short
python -m todo_app complete a1b2

# Correct - 8+ characters
python -m todo_app complete a1b2c3d4
```

### Multiple Tasks Match

If two tasks share the same first 8 characters (rare), provide more characters:
```bash
# Error: Multiple tasks match 'a1b2c3d4'
python -m todo_app complete a1b2c3d4e5f6
```

## Data Persistence

**Important**: This is an in-memory application. All tasks are lost when the application exits. This is by design for Phase I.

Future phases will add persistent storage options.
