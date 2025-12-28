# Data Model: Phase I Core Todo Logic & CLI

**Feature**: 001-core-todo-cli
**Date**: 2025-12-28
**Source**: [spec.md](./spec.md) Key Entities section

## Entity: Task

Represents a single todo item in the application.

### Attributes

| Field | Type | Required | Default | Constraints |
|-------|------|----------|---------|-------------|
| `id` | UUID v4 | Yes | Auto-generated | Unique identifier |
| `title` | string | Yes | - | 1-200 characters |
| `description` | string | No | `""` (empty) | No length limit |
| `completed` | boolean | Yes | `False` | - |
| `created_at` | datetime | Yes | Current UTC time | ISO 8601 format |
| `updated_at` | datetime | Yes | Current UTC time | ISO 8601 format |

### Pydantic Model Definition

```python
from datetime import datetime, timezone
from uuid import UUID, uuid4

from pydantic import BaseModel, Field, field_validator


class Task(BaseModel):
    """A todo task with validation.

    Attributes:
        id: Unique identifier (UUID v4).
        title: Task name (1-200 characters).
        description: Additional details (optional).
        completed: Whether the task is done.
        created_at: When the task was created.
        updated_at: When the task was last modified.
    """

    id: UUID = Field(default_factory=uuid4)
    title: str = Field(min_length=1, max_length=200)
    description: str = Field(default="")
    completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    model_config = {
        "frozen": False,  # Allow updates
        "str_strip_whitespace": True,  # Strip whitespace from title
    }
```

### Validation Rules

1. **Title Validation**:
   - Minimum length: 1 character (after whitespace stripping)
   - Maximum length: 200 characters
   - Whitespace-only titles are invalid
   - Any printable characters allowed (including Unicode)

2. **ID Generation**:
   - Auto-generated UUID v4 on creation
   - Can accept externally provided UUID (for testing)

3. **Timestamp Rules**:
   - `created_at`: Set once at creation, never modified
   - `updated_at`: Updated whenever title, description, or completed changes

### State Transitions

```
┌─────────────┐     toggle()      ┌─────────────┐
│   PENDING   │ ───────────────▶  │  COMPLETED  │
│ completed=  │                   │ completed=  │
│   False     │ ◀───────────────  │    True     │
└─────────────┘     toggle()      └─────────────┘
```

**Transitions**:
- `PENDING → COMPLETED`: `toggle_complete()` when `completed=False`
- `COMPLETED → PENDING`: `toggle_complete()` when `completed=True`

### Example Instances

**Minimal Task (title only)**:
```json
{
  "id": "a1b2c3d4-e5f6-4789-abcd-ef0123456789",
  "title": "Buy groceries",
  "description": "",
  "completed": false,
  "created_at": "2025-12-28T10:30:00Z",
  "updated_at": "2025-12-28T10:30:00Z"
}
```

**Complete Task (all fields)**:
```json
{
  "id": "b2c3d4e5-f6a7-4890-bcde-f01234567890",
  "title": "Call mom",
  "description": "Wish her happy birthday",
  "completed": true,
  "created_at": "2025-12-28T09:00:00Z",
  "updated_at": "2025-12-28T14:00:00Z"
}
```

## Custom Exceptions

These exceptions support the service layer's error handling:

```python
class TaskError(Exception):
    """Base exception for task-related errors."""
    pass


class TaskNotFoundError(TaskError):
    """Raised when a task ID doesn't match any stored task."""
    pass


class MultipleTasksFoundError(TaskError):
    """Raised when a partial ID matches multiple tasks."""
    pass


class PartialIdTooShortError(TaskError):
    """Raised when partial ID is less than 8 characters."""
    pass
```

## Storage Interface

The `TaskStore` class manages Task persistence:

```python
class TaskStore:
    """In-memory storage for Task entities.

    Uses a dictionary for O(1) operations by UUID.
    """

    def add(self, task: Task) -> None:
        """Store a new task."""

    def get(self, task_id: UUID) -> Task | None:
        """Retrieve task by exact UUID."""

    def get_all(self) -> list[Task]:
        """Retrieve all tasks."""

    def update(self, task: Task) -> None:
        """Update an existing task."""

    def delete(self, task_id: UUID) -> bool:
        """Remove a task by UUID. Returns True if found."""

    def find_by_partial_id(self, partial_id: str) -> list[Task]:
        """Find tasks where UUID starts with partial_id."""
```

## Relationships

This Phase I implementation has a single entity with no relationships:

```
┌─────────────────────────────────────────────────────────────┐
│                         TaskStore                           │
│                                                             │
│   ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐       │
│   │ Task 1  │  │ Task 2  │  │ Task 3  │  │  ...    │       │
│   └─────────┘  └─────────┘  └─────────┘  └─────────┘       │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

Future phases may introduce:
- Categories/Tags (many-to-many with Task)
- Users (one-to-many with Task)
- Projects (one-to-many with Task)
