# Tasks: Phase I Core Todo Logic & CLI

**Input**: Design documents from `/specs/001-core-todo-cli/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/

**Tests**: TDD workflow - tests MUST be written first and FAIL before implementation.

**Organization**: Tasks follow user-requested phase structure with TDD workflow.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Source**: `src/todo_app/`
- **Tests**: `tests/unit/`, `tests/integration/`

---

## Phase 1: Environment & Models

**Purpose**: Project initialization, dependency setup, and data structures.

- [x] T001 Create project directory structure per plan.md (`src/todo_app/`, `tests/unit/`, `tests/integration/`)
- [x] T002 Create pyproject.toml with dependencies (pydantic>=2.0.0, rich>=13.0.0, pytest>=8.0.0, pytest-cov>=4.0.0, ruff>=0.1.0, mypy>=1.8.0)
- [x] T003 Create src/todo_app/__init__.py with package version info
- [x] T004 Create tests/__init__.py and tests/conftest.py with pytest fixtures
- [x] T005 [P] Create tests/unit/__init__.py
- [x] T006 [P] Create tests/integration/__init__.py
- [x] T007 Create tests/unit/test_models.py with Task model validation tests (TDD: write tests first, expect FAIL)
- [x] T008 Create src/todo_app/models.py with Task Pydantic model and custom exceptions (implement to make T007 PASS)
- [x] T009 Run pytest tests/unit/test_models.py to verify all model tests pass

**Checkpoint**: Environment ready, Task model validated. Run `pytest tests/unit/test_models.py` to verify.

---

## Phase 2: Storage & Service Logic

**Purpose**: Core "brain" of the app including TaskStore and TaskService with Partial ID algorithm.

### Storage Layer

- [x] T010 Create tests/unit/test_storage.py with TaskStore tests including find_by_partial_id (TDD: write tests first, expect FAIL)
- [x] T011 Create src/todo_app/storage.py with TaskStore class implementing dict-based storage (implement to make T010 PASS)
- [x] T012 Run pytest tests/unit/test_storage.py to verify all storage tests pass

### Service Layer

- [x] T013 Create tests/unit/test_service.py with TaskService tests for all operations (TDD: write tests first, expect FAIL)
- [x] T014 Create src/todo_app/service.py with TaskService class implementing business logic (implement to make T013 PASS)
- [x] T015 Run pytest tests/unit/test_service.py to verify all service tests pass

### Partial ID Collision Validation (FR-008)

- [x] T016 Add specific test cases in tests/unit/test_service.py for Partial ID collision handling:
  - Test: partial ID < 8 chars raises PartialIdTooShortError
  - Test: partial ID matching 0 tasks raises TaskNotFoundError
  - Test: partial ID matching 1 task returns correct task
  - Test: partial ID matching multiple tasks raises MultipleTasksFoundError
- [x] T017 Run pytest tests/unit/test_service.py -k "partial" to verify FR-008 compliance

**Checkpoint**: Core logic complete. Run `pytest tests/unit/` to verify all unit tests pass.

---

## Phase 3: CLI & UI

**Purpose**: Command parsing with argparse and rich output formatting.

- [x] T018 Create tests/integration/test_cli.py with CLI command tests for all commands (TDD: write tests first, expect FAIL)
- [x] T019 Create src/todo_app/cli.py with argparse subcommands and rich output formatting (implement to make T018 PASS)
- [x] T020 Add src/todo_app/__main__.py entry point for `python -m todo_app`
- [x] T021 Run pytest tests/integration/test_cli.py to verify all CLI tests pass

### CLI Commands Implementation Detail

- [x] T022 [P] Implement `add` command in cli.py with --title and --description args
- [x] T023 [P] Implement `list` command in cli.py with rich Table output and color-coded status
- [x] T024 [P] Implement `complete` command in cli.py with partial ID support
- [x] T025 [P] Implement `incomplete` command in cli.py with partial ID support
- [x] T026 [P] Implement `update` command in cli.py with --title and --description args
- [x] T027 [P] Implement `delete` command in cli.py with partial ID support
- [x] T028 Implement error handling in cli.py with rich Panel for error messages
- [x] T029 Implement --help and --version global options in cli.py

**Checkpoint**: CLI complete. Run `python -m todo_app --help` to verify commands available.

---

## Phase 4: Verification

**Purpose**: Final integration tests and coverage validation.

- [x] T030 Run full test suite: `pytest tests/ -v`
- [x] T031 Run coverage check: `pytest --cov=src/todo_app --cov-report=term-missing --cov-fail-under=90`
- [x] T032 Run type checking: `mypy src/todo_app`
- [x] T033 Run linting: `ruff check src/todo_app tests`
- [x] T034 Manual verification: Execute quickstart.md scenarios end-to-end
- [x] T035 Verify FR-008 (Partial ID Collision) works correctly via manual CLI test:
  - Add two tasks
  - Attempt delete with partial ID matching both (should error)
  - Delete with more specific partial ID (should succeed)

**Checkpoint**: All tests pass, coverage >= 90%, no type/lint errors.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1 (Setup)**: No dependencies - start immediately
- **Phase 2 (Storage/Service)**: Depends on Phase 1 completion
- **Phase 3 (CLI)**: Depends on Phase 2 completion
- **Phase 4 (Verification)**: Depends on Phase 3 completion

### Within-Phase Dependencies

**Phase 1**:
- T001 → T002 → T003 (sequential project setup)
- T004 → T005, T006 (conftest before test packages)
- T007 → T008 → T009 (TDD: test → implement → verify)

**Phase 2**:
- T010 → T011 → T012 (TDD: storage test → implement → verify)
- T013 → T014 → T015 (TDD: service test → implement → verify)
- T016 → T017 (FR-008 validation)

**Phase 3**:
- T018 → T019 → T020 → T021 (TDD: CLI test → implement → entry point → verify)
- T022-T027 can run in parallel after T019 base structure exists
- T028, T029 after command implementations

**Phase 4**:
- All verification tasks are sequential

### Parallel Opportunities

```bash
# Phase 1 - After T004:
Task T005: Create tests/unit/__init__.py
Task T006: Create tests/integration/__init__.py

# Phase 3 - After T019 base structure:
Task T022: Implement add command
Task T023: Implement list command
Task T024: Implement complete command
Task T025: Implement incomplete command
Task T026: Implement update command
Task T027: Implement delete command
```

---

## User Story Mapping

| Task Range | User Story | Description |
|------------|------------|-------------|
| T001-T009 | Foundation | Project setup, models (all stories need) |
| T010-T017 | Foundation | Storage and service (all stories need) |
| T022 | US1 (P1) | Add a Task |
| T023 | US2 (P1) | View Task List |
| T024-T025 | US3 (P2) | Mark Complete/Incomplete |
| T027 | US4 (P2) | Delete a Task |
| T026 | US5 (P3) | Update a Task |

---

## Implementation Strategy

### MVP First (Phase 1-2 + US1/US2)

1. Complete Phase 1: Environment & Models
2. Complete Phase 2: Storage & Service Logic
3. Implement T022 (add) and T023 (list) only
4. **STOP and VALIDATE**: Can add and view tasks
5. Deploy/demo as MVP

### Full Feature Delivery

1. Phase 1 → Phase 2 → Phase 3 → Phase 4
2. Each phase ends with verification checkpoint
3. All 35 tasks for complete feature

---

## Notes

- TDD workflow: Write test file FIRST, run to see FAIL, then implement
- [P] tasks can run in parallel (different files)
- Verify after each phase before proceeding
- FR-008 (Partial ID Collision) has dedicated validation tasks (T016, T017, T035)
- Coverage target: 90% minimum
