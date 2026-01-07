# Data Model: Full-Stack Todo Web App

**Feature**: [spec.md](./spec.md)
**Plan**: [plan.md](./plan.md)

## Entities

### User
Represents an authenticated person in the system.

- `id`: String (Primary Key) - Unique identifier from Better Auth user session
- `email`: String (Unique) - User's email address
- `created_at`: DateTime - Account creation timestamp
- `updated_at`: DateTime - Last update timestamp

### Task
Represents a to-do item owned by a specific user.

- `id`: UUID (Primary Key) - Unique identifier for the task
- `user_id`: String (Indexed, Foreign Key) - ID of the user who owns this task
- `title`: String (max 255) - The task description/title
- `is_completed`: Boolean (Default: False) - Completion status
- `created_at`: DateTime - Creation timestamp
- `updated_at`: DateTime - Last update timestamp

## Relationships

- **User (1) <-> Task (N)**: Each user can own multiple tasks. A task must belong to exactly one user.
- **Enforcement**: Foreign key `user_id` on Task table references `User.id`.

## Validation Rules

### Task
- `title`: Must be non-empty and maximum 255 characters.
- `user_id`: Must be a valid ID from an authenticated session.
- `is_completed`: Boolean value.

## State Transitions

### Task Status
- **Pending** (default): `is_completed = False`
- **Completed**: `is_completed = True`
- Transitions between Pending and Completed are allowed in both directions.

## Implementation (SQLModel)

```python
from uuid import UUID, uuid4
from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field

class Task(SQLModel, table=True):
    id: Optional[UUID] = Field(default_factory=uuid4, primary_key=True)
    user_id: str = Field(index=True)
    title: str = Field(max_length=255)
    is_completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class TaskCreate(SQLModel):
    title: str = Field(max_length=255)

class TaskUpdate(SQLModel):
    title: Optional[str] = Field(None, max_length=255)
    is_completed: Optional[bool] = None
```

## Database Constraints

- **Primary Key**: `id` (UUID)
- **Index**: `user_id` (B-tree) for fast filtering and user isolation
- **Not Null**: `user_id`, `title`, `is_completed`, `created_at`
- **User Isolation**: All queries MUST include `WHERE user_id = :current_user_id`
