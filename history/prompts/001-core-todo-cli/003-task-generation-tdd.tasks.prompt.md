---
id: 003
title: Task Generation with TDD Workflow
stage: tasks
date: 2025-12-28
surface: agent
model: claude-sonnet-4-5-20250929
feature: 001-core-todo-cli
branch: 001-core-todo-cli
user: Administrator
command: /sp.tasks
labels: ["tasks", "tdd", "implementation", "planning"]
links:
  spec: specs/001-core-todo-cli/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-core-todo-cli/tasks.md
tests:
  - N/A (task generation phase)
---

## Prompt

Context: Reference the approved plan in specs/001-core-todo-cli/plan.md.

Task Generation Guidelines:

    Phase-Based Breakdown: Organize tasks into the following phases:

        Phase 1: Environment & Models: Dependency setup and data structures.

        Phase 2: Storage & Service Logic: The core "brain" of the app including the Partial ID algorithm.

        Phase 3: CLI & UI: Command parsing and rich formatting.

        Phase 4: Verification: Final integration tests and 100% coverage check.

    TDD Workflow: Every logic task must include a sub-task for creating the corresponding test file first (e.g., "Create tests/unit/test_service.py before implementing service.py").

    Atomic Tasks: Ensure tasks are small enough to be completed in single agent steps.

    Validation Checkpoints: Include a task to verify the "Partial ID Collision" requirement (FR-008) specifically.

Output: Create @specs/001-core-todo-cli/tasks.md.

Final Instruction: Once the tasks are generated, summarize the first 3 tasks I need to start with.

## Response snapshot

Generated tasks.md with 35 tasks organized in 4 phases with TDD workflow:

**Phase 1: Environment & Models** (T001-T009)
- Project structure, pyproject.toml, package init
- TDD: test_models.py → models.py → verify

**Phase 2: Storage & Service Logic** (T010-T017)
- TDD: test_storage.py → storage.py → verify
- TDD: test_service.py → service.py → verify
- FR-008 Partial ID Collision validation (T016-T017)

**Phase 3: CLI & UI** (T018-T029)
- TDD: test_cli.py → cli.py → verify
- All 6 commands (add, list, complete, incomplete, update, delete)
- Error handling with rich panels

**Phase 4: Verification** (T030-T035)
- Full test suite, coverage >= 90%
- Type checking, linting
- Manual FR-008 validation

**Summary**: 35 total tasks, 9 parallel opportunities, MVP = Phase 1-2 + add/list commands

## Outcome

- Impact: Complete task breakdown ready for /sp.implement
- Tests: TDD workflow embedded in task sequence
- Files: specs/001-core-todo-cli/tasks.md
- Next prompts: /sp.implement to execute tasks
- Reflection: User requested specific phase structure and TDD workflow which shaped task organization

## Evaluation notes (flywheel)

- Failure modes observed: None - clear task generation guidelines provided
- Graders run and results (PASS/FAIL): Task format validation PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
