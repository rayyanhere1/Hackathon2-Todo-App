# Feature Specification: Phase I Core Todo Logic & CLI

**Feature Branch**: `001-core-todo-cli`
**Created**: 2025-12-28
**Status**: Draft
**Input**: User description: "Phase I Core Todo Logic & CLI - Python 3.13+ Console Todo application"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add a Task (Priority: P1)

As a user, I want to add a task so I don't forget it.

**Why this priority**: This is the foundational feature - without the ability to create tasks, no other functionality has value. Users must be able to capture tasks before they can manage them.

**Independent Test**: Can be fully tested by running the add command with a title and verifying the task appears in storage with a generated UUID, timestamps, and pending status.

**Acceptance Scenarios**:

1. **Given** the application is running, **When** I add a task with title "Buy groceries", **Then** a new task is created with:
   - A unique UUID v4 identifier
   - The provided title
   - Status set to incomplete (pending)
   - created_at timestamp set to current time
   - updated_at timestamp set to current time
   - Empty description (optional field)

2. **Given** the application is running, **When** I add a task with title "Call mom" and description "Wish her happy birthday", **Then** the task is created with both title and description stored.

3. **Given** the application is running, **When** I try to add a task with an empty title, **Then** the system displays an error message and the task is not created.

4. **Given** the application is running, **When** I try to add a task with a title exceeding 200 characters, **Then** the system displays a validation error and the task is not created.

---

### User Story 2 - View Task List (Priority: P1)

As a user, I want to see all tasks in a beautiful table so I can track progress.

**Why this priority**: Viewing tasks is essential for any task management - users need visibility into their tasks to manage them effectively. Co-priority with adding tasks as both are needed for minimum viable product.

**Independent Test**: Can be fully tested by adding several tasks and running the list command, verifying all tasks appear in a formatted table with correct status indicators.

**Acceptance Scenarios**:

1. **Given** I have added tasks with various statuses, **When** I request to view all tasks, **Then** I see a formatted table displaying:
   - Task ID (or partial ID for readability)
   - Title
   - Status with color coding (Green for completed, Yellow for pending)
   - Created timestamp

2. **Given** no tasks exist in the system, **When** I request to view all tasks, **Then** I see a friendly message indicating no tasks are available.

3. **Given** I have tasks with long titles, **When** I view the task list, **Then** titles are displayed appropriately (truncated or wrapped) to maintain table readability.

---

### User Story 3 - Mark Task Complete/Incomplete (Priority: P2)

As a user, I want to toggle a task's completion status so I can track what I've accomplished.

**Why this priority**: After creating and viewing tasks, users need to mark progress. This is core to the task management workflow.

**Independent Test**: Can be tested by creating a task, marking it complete, verifying status change, then toggling back to incomplete.

**Acceptance Scenarios**:

1. **Given** a pending task exists, **When** I mark it as complete, **Then** the task status changes to completed and updated_at timestamp is refreshed.

2. **Given** a completed task exists, **When** I mark it as incomplete, **Then** the task status changes to pending and updated_at timestamp is refreshed.

3. **Given** I provide an ID that doesn't match any task, **When** I try to toggle status, **Then** the system displays an error message indicating the task was not found.

---

### User Story 4 - Delete a Task (Priority: P2)

As a user, I want to delete a task by typing just the first few characters of its ID so I can remove tasks I no longer need without typing the full UUID.

**Why this priority**: Deletion is important for maintaining a clean task list, and partial ID matching significantly improves user experience.

**Independent Test**: Can be tested by creating a task, deleting it using the first 8 characters of its ID, and verifying it no longer appears in the task list.

**Acceptance Scenarios**:

1. **Given** a task exists with ID starting with "a1b2c3d4", **When** I delete using "a1b2c3d4" (8 characters), **Then** the task is removed from storage.

2. **Given** a task exists, **When** I delete using the full UUID, **Then** the task is removed from storage.

3. **Given** multiple tasks exist where two share the same first 8 characters, **When** I try to delete using those 8 characters, **Then** the system displays an error indicating multiple matches and requires more specific input.

4. **Given** I provide a partial ID that doesn't match any task, **When** I try to delete, **Then** the system displays an error message indicating no matching task was found.

---

### User Story 5 - Update a Task (Priority: P3)

As a user, I want to modify a task's title or description so I can correct mistakes or add details.

**Why this priority**: While important, updating is less frequent than adding, viewing, completing, or deleting tasks.

**Independent Test**: Can be tested by creating a task, updating its title and/or description, and verifying the changes are reflected in the task list.

**Acceptance Scenarios**:

1. **Given** a task exists, **When** I update its title to "New title", **Then** the title is changed and updated_at timestamp is refreshed.

2. **Given** a task exists with no description, **When** I add a description, **Then** the description is stored and updated_at timestamp is refreshed.

3. **Given** a task exists with a description, **When** I update with an empty description, **Then** the description is cleared.

4. **Given** I try to update a task with an invalid title (empty or over 200 chars), **When** I submit the update, **Then** the system displays a validation error and the task remains unchanged.

---

### Edge Cases

- What happens when user provides a partial ID shorter than 8 characters?
  - System MUST require minimum 8 characters for partial ID matching and display an error if fewer are provided.

- How does system handle special characters in task titles?
  - System MUST accept any printable characters in titles (including Unicode) as long as length constraints are met.

- What happens when the in-memory storage is empty and user tries to delete/update/complete?
  - System MUST display appropriate "no tasks found" or "task not found" error messages.

- How are timestamps displayed to users?
  - Timestamps MUST be displayed in a human-readable format (e.g., "2025-12-28 14:30").

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to create a task with a required title (1-200 characters) and optional description.
- **FR-002**: System MUST generate a unique UUID v4 identifier for each new task.
- **FR-003**: System MUST automatically set created_at and updated_at timestamps when a task is created.
- **FR-004**: System MUST validate that task titles are between 1 and 200 characters.
- **FR-005**: System MUST allow users to view all tasks in a formatted table with color-coded status indicators.
- **FR-006**: System MUST display completed tasks in green and pending tasks in yellow.
- **FR-007**: System MUST allow users to delete a task by full UUID or partial ID (minimum 8 characters).
- **FR-008**: System MUST reject deletion when partial ID matches multiple tasks, requiring more specific input.
- **FR-009**: System MUST allow users to update a task's title and/or description.
- **FR-010**: System MUST update the updated_at timestamp whenever a task is modified.
- **FR-011**: System MUST allow users to toggle a task's completion status (complete/incomplete).
- **FR-012**: System MUST store all tasks in memory during application runtime (data is not persisted between sessions).
- **FR-013**: System MUST display clear, actionable error messages in styled panels for all error conditions.
- **FR-014**: System MUST provide help text explaining available commands and their usage.

### Key Entities

- **Task**: Represents a single todo item with the following attributes:
  - **id**: Unique identifier (UUID v4 format)
  - **title**: Task name (required, 1-200 characters)
  - **description**: Additional details (optional, no length limit)
  - **completed**: Completion status (boolean, defaults to false/pending)
  - **created_at**: Timestamp when task was created (ISO format)
  - **updated_at**: Timestamp when task was last modified (ISO format)

## Assumptions

- The application runs as a single-user console application (no multi-user or concurrent access considerations).
- Session duration is a single application run; users understand data is lost on exit.
- Partial ID matching with 8 characters provides sufficient uniqueness for typical task volumes (< 1000 tasks).
- Users interact via command-line arguments or a simple command loop (implementation detail for plan phase).

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can add a new task in under 5 seconds (single command execution).
- **SC-002**: Users can view their complete task list in under 2 seconds.
- **SC-003**: Users can identify task status at a glance through color coding (green = done, yellow = pending).
- **SC-004**: Users can delete a task using only 8 characters of its ID instead of the full 36-character UUID.
- **SC-005**: 100% of invalid inputs (empty title, title > 200 chars, non-existent task ID) result in clear error messages.
- **SC-006**: All task operations (add, list, update, delete, toggle) complete successfully when valid input is provided.
- **SC-007**: Every functional requirement has a corresponding passing test case.
