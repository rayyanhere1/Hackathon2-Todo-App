# Implementation Plan: Phase I Core Todo Logic & CLI

**Branch**: `001-core-todo-cli` | **Date**: 2025-12-28 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-core-todo-cli/spec.md`

## Summary

Implement a Python 3.13+ console-based Todo application with full CRUD operations, in-memory storage, and a professional CLI using the rich library. The application follows a clean layered architecture with Pydantic models, a service layer for business logic, and an argparse-based CLI. Key features include partial ID matching (minimum 8 characters) for improved UX and color-coded task status indicators.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: pydantic v2, rich, argparse (stdlib)
**Storage**: In-memory (dict with UUID keys for O(1) lookups)
**Testing**: pytest with pytest-cov for coverage
**Target Platform**: Cross-platform console (Windows, macOS, Linux)
**Project Type**: Single project
**Performance Goals**: All operations < 100ms for typical task volumes (< 1000 tasks)
**Constraints**: No external storage dependencies, single-user, data lost on exit
**Scale/Scope**: Single-user, < 1000 tasks per session

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Requirement | Status |
|-----------|-------------|--------|
| I. Spec-Driven Development | Spec exists at `/specs/001-core-todo-cli/spec.md` | PASS |
| II. AI-Generated Implementation | All code will be generated from this plan | PASS |
| III. Python Standards | Python 3.13+, uv for deps, pyproject.toml | PASS |
| IV. Code Quality | Service layer, Pydantic models, type hints, Google docstrings | PASS |
| V. UI/UX Standards | rich library, tables, panels, color-coded status | PASS |
| VI. In-Memory Data Persistence | Dict-based storage, no external deps | PASS |

**Result**: All gates PASS. Proceeding to Phase 0.

## Project Structure

### Documentation (this feature)

```text
specs/001-core-todo-cli/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output (CLI interface contracts)
│   └── cli-interface.md
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
src/
└── todo_app/
    ├── __init__.py      # Package initialization, version info
    ├── models.py        # Pydantic Task model with validation
    ├── storage.py       # In-memory TaskStore class
    ├── service.py       # TaskService business logic
    └── cli.py           # argparse CLI with rich output

tests/
├── __init__.py
├── conftest.py          # pytest fixtures
├── unit/
│   ├── __init__.py
│   ├── test_models.py   # Task model validation tests
│   ├── test_storage.py  # TaskStore tests
│   └── test_service.py  # TaskService tests
└── integration/
    ├── __init__.py
    └── test_cli.py      # End-to-end CLI tests

pyproject.toml           # Project configuration, dependencies
```

**Structure Decision**: Single project with `src/todo_app/` package layout following Python best practices. The `src/` directory prevents accidental imports of the package during development. Tests are at the repository root for easy discovery.

## Module Design

### models.py - Data Models

**Responsibility**: Define the Task entity with Pydantic validation.

```python
# Core model structure
class Task(BaseModel):
    id: UUID4                    # Auto-generated UUID v4
    title: str                   # 1-200 characters, validated
    description: str = ""        # Optional, no length limit
    completed: bool = False      # Default to pending
    created_at: datetime         # Set on creation
    updated_at: datetime         # Updated on any modification
```

**Validation Rules**:
- `title`: Field(min_length=1, max_length=200)
- `id`: Generated via `uuid.uuid4()` if not provided
- Timestamps: Use `datetime.now(timezone.utc)` for consistency

### storage.py - Storage Layer

**Responsibility**: Manage in-memory task storage with O(1) operations.

```python
class TaskStore:
    def __init__(self) -> None:
        self._tasks: dict[UUID, Task] = {}

    def add(self, task: Task) -> None
    def get(self, task_id: UUID) -> Task | None
    def get_all(self) -> list[Task]
    def update(self, task: Task) -> None
    def delete(self, task_id: UUID) -> bool
    def find_by_partial_id(self, partial_id: str) -> list[Task]
```

**Partial ID Algorithm**:
1. Validate `partial_id` length >= 8 characters
2. Convert all stored UUIDs to string (without hyphens)
3. Filter tasks where UUID string starts with `partial_id`
4. Return list of matches (0, 1, or multiple)

### service.py - Business Logic

**Responsibility**: Orchestrate operations, enforce business rules, manage timestamps.

```python
class TaskService:
    def __init__(self, store: TaskStore) -> None

    def create_task(self, title: str, description: str = "") -> Task
    def list_tasks(self) -> list[Task]
    def get_task(self, task_id: str) -> Task  # Accepts full or partial ID
    def update_task(self, task_id: str, title: str | None, description: str | None) -> Task
    def delete_task(self, task_id: str) -> None
    def toggle_complete(self, task_id: str) -> Task
```

**Error Handling**:
- `TaskNotFoundError`: When task_id doesn't match any task
- `MultipleTasksFoundError`: When partial ID matches multiple tasks
- `ValidationError`: When input fails Pydantic validation (title too short/long)
- `PartialIdTooShortError`: When partial ID < 8 characters

### cli.py - User Interface

**Responsibility**: Parse commands, format output, display errors.

**Commands**:
| Command | Arguments | Description |
|---------|-----------|-------------|
| `add` | `--title`, `--description` | Create new task |
| `list` | (none) | Show all tasks in table |
| `complete` | `<task_id>` | Mark task as complete |
| `incomplete` | `<task_id>` | Mark task as incomplete |
| `update` | `<task_id>`, `--title`, `--description` | Modify task |
| `delete` | `<task_id>` | Remove task |

**Rich Output Components**:
- `Table`: For task listing with columns (ID, Title, Status, Created)
- `Panel`: For error messages and success confirmations
- Status colors: `[green]Done[/green]`, `[yellow]Pending[/yellow]`

## Partial ID Matching Algorithm

**Requirements** (from spec FR-007, FR-008):
- Accept full UUID (36 chars with hyphens) or partial ID (8+ chars)
- Reject partial IDs < 8 characters with clear error
- Handle collision: multiple matches = error requiring more specific input

**Implementation**:

```python
def resolve_task_id(self, input_id: str) -> UUID:
    """Resolve a full or partial task ID to a single UUID.

    Args:
        input_id: Full UUID or partial ID (minimum 8 characters)

    Returns:
        The resolved UUID

    Raises:
        PartialIdTooShortError: If partial ID < 8 characters
        TaskNotFoundError: If no tasks match
        MultipleTasksFoundError: If multiple tasks match partial ID
    """
    # Normalize: remove hyphens for comparison
    normalized = input_id.replace("-", "").lower()

    # Check minimum length for partial IDs
    if len(normalized) < 8:
        raise PartialIdTooShortError(
            f"Partial ID must be at least 8 characters (got {len(normalized)})"
        )

    # Try exact match first (full UUID)
    if len(normalized) == 32:  # Full UUID without hyphens
        try:
            uuid_obj = UUID(input_id)
            task = self._store.get(uuid_obj)
            if task:
                return uuid_obj
        except ValueError:
            pass

    # Partial match
    matches = self._store.find_by_partial_id(normalized)

    if len(matches) == 0:
        raise TaskNotFoundError(f"No task found matching '{input_id}'")
    if len(matches) > 1:
        raise MultipleTasksFoundError(
            f"Multiple tasks match '{input_id}'. Please provide more characters."
        )

    return matches[0].id
```

## Complexity Tracking

> No constitution violations. All design decisions align with principles.

| Decision | Rationale |
|----------|-----------|
| Single `src/` package | Simplest structure for console app; no web/mobile components |
| Dict storage | O(1) lookup by UUID; simple iteration for partial match |
| Custom exceptions | Clear error types for CLI to format appropriately |
| argparse over click | Stdlib; no extra dependency; sufficient for simple CLI |
