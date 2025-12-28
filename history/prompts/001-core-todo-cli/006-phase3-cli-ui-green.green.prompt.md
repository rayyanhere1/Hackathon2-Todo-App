---
id: 006
title: Phase 3 CLI and UI Implementation
stage: green
date: 2025-12-28
surface: agent
model: claude-sonnet-4-5-20250929
feature: 001-core-todo-cli
branch: 001-core-todo-cli
user: Administrator
command: /sp.implement
labels: ["implementation", "tdd", "cli", "argparse", "rich", "phase3", "green"]
links:
  spec: specs/001-core-todo-cli/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - src/todo_app/cli.py
  - src/todo_app/__main__.py
  - tests/integration/test_cli.py
tests:
  - tests/integration/test_cli.py (20 tests, all passing)
---

## Prompt

Focus: Turning the logic into a usable tool with argparse and rich.

Objective: Execute Phase 3: CLI & UI (Tasks T018-T029) from @specs/001-core-todo-cli/tasks.md.

Requirements:
- Integration Testing: Create tests/integration/test_cli.py to simulate command-line calls.
- CLI Framework: Use argparse to map commands (add, list, complete, etc.) to TaskService methods.
- Rich UI: Implement the list command using a rich.table.Table. Use green for "Done" and yellow for "Pending".
- Error Handling: Catch application exceptions (like TaskNotFoundError) and display them in a rich.panel.Panel with a red border.

Stop Point: Stop after T029 once the CLI is manually testable.

## Response snapshot

Completed all 12 Phase 3 tasks following TDD workflow:

**Integration Tests (T018)**:
- test_cli.py: 20 tests covering help, version, all commands, error handling
- Uses subprocess to run CLI as separate process

**CLI Implementation (T019-T029)**:
- cli.py: argparse with 6 subcommands (add, list, complete, incomplete, update, delete)
- Rich Table for task listing with color-coded status
- Rich Panel for success/error messages
- __main__.py entry point for `python -m todo_app`

**Commands Implemented**:
- add: --title (required), --description (optional)
- list: Table with ID, Title, Status (green/yellow), Created
- complete/incomplete: Partial ID support (8+ chars)
- update: --title, --description with validation
- delete: Partial ID support with confirmation

**Error Handling**:
- PartialIdTooShortError: "Task ID must be at least 8 characters"
- TaskNotFoundError: "No task found matching 'xyz'"
- MultipleTasksFoundError: "Multiple tasks match... Please provide more characters."
- ValidationError: Title validation messages
- All errors displayed in red-bordered Panel

**Test Results**: 20 passed in 14.94s

## Outcome

- Impact: Phase 3 complete - CLI is fully functional and manually testable
- Tests: 20 integration tests passing
- Files: 3 files created (cli.py, __main__.py, test_cli.py)
- Next prompts: /sp.implement for Phase 4 (Verification)
- Reflection: In-memory storage means each subprocess call has fresh state - tests adjusted accordingly

## Evaluation notes (flywheel)

- Failure modes observed: Initial test expected cross-process persistence (not possible with in-memory storage)
- Graders run and results (PASS/FAIL): pytest 20/20 PASS, manual testing PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
