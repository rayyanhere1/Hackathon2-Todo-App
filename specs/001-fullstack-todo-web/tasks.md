---

description: "Task list for feature implementation"
---

# Tasks: Full-Stack Todo Web App

**Input**: Design documents from `/specs/001-fullstack-todo-web/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), data-model.md (entities), contracts/ (endpoints), quickstart.md (test scenarios)
**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Web app**: `backend/src/`, `frontend/src/`
- Paths shown below assume web app structure from plan.md

---

## Phase 1: Setup (Backend Scaffolding)

**Purpose**: Initialize backend project with uv and install core dependencies

- [X] T001 Initialize backend project structure with src/ directory
- [X] T002 Initialize Python project with uv and pyproject.toml
- [X] T003 Install FastAPI dependencies (fastapi, uvicorn[standard], sqlmodel, psycopg[binary])
- [X] T004 Create backend/src/ directory structure (models/, services/, api/)
- [X] T005 [P] Create __init__.py files in all source directories

**Checkpoint**: Backend project structure initialized and dependencies installed

---

## Phase 2: Database & Neon

**Purpose**: Set up Task model and Neon PostgreSQL connection logic

- [X] T006 Create backend/src/models/db.py with Neon connection string logic
- [X] T007 Create backend/src/models/task.py with SQLModel Task entity
- [X] T008 Create backend/src/models/__init__.py
- [X] T009 Configure NEON_CONNECTION_STRING environment variable placeholder

**Checkpoint**: Database model and Neon connection logic ready

---

## Phase 3: Auth & Middleware

**Purpose**: Implement JWT verification service using BETTER_AUTH_SECRET

- [X] T010 Create backend/src/services/auth_service.py with JWT verification logic
- [X] T011 Create backend/src/services/__init__.py
- [X] T012 Create backend/src/api/dependencies.py with FastAPI dependency injection for JWT and DB session
- [X] T013 Create backend/src/api/__init__.py
- [X] T014 Configure BETTER_AUTH_SECRET environment variable placeholder

**Checkpoint**: Authentication middleware and dependencies ready

---

## Phase 4: API Endpoints

**Purpose**: Implement CRUD routes in backend/src/api/v1/tasks.py

- [X] T015 Create backend/src/api/v1/__init__.py
- [X] T016 Create backend/src/api/v1/tasks.py with FastAPI router
- [X] T017 [US2] Implement GET /tasks endpoint (fetch user-specific list, ordered by created_at DESC)
- [X] T018 [US2] Implement POST /tasks endpoint (create task, return 201)
- [X] T019 [US3] Implement PATCH /tasks/{id} endpoint (update completion or title)
- [X] T020 [US3] Implement DELETE /tasks/{id} endpoint (remove task, return 204)
- [X] T021 Create backend/main.py entry point with FastAPI app and /api/v1 router inclusion

**Checkpoint**: Backend API endpoints complete

---

## Phase 5: Frontend Scaffolding

**Purpose**: Initialize Next.js project and Tailwind CSS setup

- [X] T022 Create frontend/ directory structure
- [X] T023 Initialize Next.js project with npx create-next-app (App Router, TypeScript)
- [X] T024 Install frontend dependencies (better-auth, @tanstack/react-query for real-time)
- [X] T025 Configure Tailwind CSS
- [X] T026 Create frontend/src/lib/ directory

**Checkpoint**: Frontend project initialized and dependencies installed

---

## Phase 6: UI Components

**Purpose**: Build Navbar, TaskCard, TaskForm, and main dashboard components

- [X] T027 Create frontend/src/components/Navbar.tsx (navigation component)
- [X] T028 Create frontend/src/components/TaskCard.tsx (individual task display with completion toggle)
- [X] T029 Create frontend/src/components/TaskForm.tsx (task creation form with title input)
- [X] T030 [US2] Create frontend/src/app/tasks/page.tsx (main task list view)
- [X] T031 [US2] Integrate TaskForm, TaskCard components in task list page

**Checkpoint**: Core UI components created and integrated

---

## Phase 7: Foundational (Frontend Auth)

**Purpose**: Implement Better Auth integration and API client

- [X] T032 [US1] Create frontend/src/app/api/auth/[...nextauth]/route.ts (Better Auth configuration)
- [X] T033 [US1] Create frontend/src/app/layout.tsx (root layout with authentication wrapper)
- [X] T034 Create frontend/src/app/page.tsx (sign in / sign up pages)
- [X] T035 Create frontend/src/components/AuthWrapper.tsx (authentication state wrapper)
- [X] T036 Create frontend/src/lib/api-client.ts (typed fetch wrapper with JWT bearer token)
- [X] T037 Configure NEXT_PUBLIC_API_URL and BETTER_AUTH_SECRET environment variables

**Checkpoint**: Frontend authentication and API client ready

---

## Phase 8: User Story 1 - User Authentication and Session Management (Priority: P1) 🎯 MVP

**Goal**: Users can sign up, sign in, sign out, and persist sessions across page refreshes

**Independent Test**: Can be fully tested by signing up a new user, signing out, and signing back in to verify session persistence and data access control

### Implementation for User Story 1

- [X] T038 [US1] Configure Better Auth for email/password authentication in route.ts
- [X] T039 [US1] Implement sign up form with email/password inputs in page.tsx
- [X] T040 [US1] Implement sign in form with email/password inputs in page.tsx
- [X] T041 [US1] Implement sign out functionality with session termination
- [X] T042 [US1] Add session persistence checks on page refresh
- [X] T043 [US1] Add automatic redirect to sign in page for expired sessions
- [X] T044 [US1] Integrate AuthWrapper in app/layout.tsx
- [X] T045 [US1] Add authentication state management for protected routes

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 9: User Story 2 - Task Creation and Viewing (Priority: P2)

**Goal**: Authenticated users can create tasks, view their personal task list with empty state, and see tasks ordered by creation date

**Independent Test**: Can be fully tested by creating multiple tasks and verifying they appear in user's task list in expected order and format

### Implementation for User Story 2

- [X] T046 [P] [US2] Create frontend/src/components/EmptyState.tsx (empty list message component)
- [X] T047 [US2] Implement task creation API call in page.tsx
- [X] T048 [US2] Add validation for empty task titles (client-side error message)
- [X] T049 [US2] Add validation for task titles over 255 characters (client-side error message)
- [X] T050 [US2] Fetch and display task list from GET /tasks endpoint in page.tsx
- [X] T051 [US2] Sort tasks by created_at DESC (newest first) in UI
- [X] T052 [US2] Add loading states for async operations
- [X] T053 [US2] Integrate API client with JWT token for all requests

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 10: User Story 3 - Task Completion and Deletion (Priority: P3)

**Goal**: Authenticated users can mark tasks as completed/incomplete and delete tasks with appropriate visual feedback

**Independent Test**: Can be fully tested by creating tasks, marking them complete, and deleting them to verify status changes and removal work correctly

### Implementation for User Story 3

- [X] T054 [P] [US3] Add completion toggle in TaskCard.tsx component
- [X] T055 [US3] Implement PATCH /tasks/{id} API call for completion toggle in TaskCard
- [X] T056 [P] [US3] Add delete button in TaskCard.tsx component
- [X] T057 [US3] Implement DELETE /tasks/{id} API call for task deletion in TaskCard
- [X] T058 [US3] Add visual indication for completed tasks (strikethrough, color, checkmark)
- [X] T059 [US3] Add confirmation dialog for task deletion
- [X] T060 [US3] Add optimistic updates for completion toggle (UI updates immediately)
- [X] T061 [US3] Add error handling for deleted task access (404 not found)

**Checkpoint**: All user stories should now be independently functional

---

## Phase 11: User Story 4 - Real-Time Task Updates (Priority: P4)

**Goal**: Task updates reflect in UI automatically across browser tabs without manual refresh

**Independent Test**: Can be tested by opening same user account in two browser tabs, making a change in one tab, and verifying update appears automatically in other tab

### Implementation for User Story 4

- [X] T062 [US4] Create frontend/src/lib/realtime.ts with polling hooks
- [X] T063 [US4] Implement usePollTasks hook in page.tsx for 5-second interval
- [X] T064 [US4] Compare fetched tasks with local state and update React components
- [X] T065 [US4] Optimize polling with useCallback and useMemo (avoid unnecessary re-renders)
- [X] T066 [US4] Add connection error handling for failed polls
- [X] T067 [US4] Add polling indicator in UI while fetching updates

**Checkpoint**: All user stories should now be independently functional with real-time updates

---

## Phase 12: User Isolation Tests (Integration)

**Purpose**: Specific tasks for P1 integration tests ensuring users never see another user's tasks

**Independent Test**: Can be fully tested by creating two test users (User A, User B) and verifying data isolation at every level

### Tests for User Isolation (P1)

- [X] T068 [P] Create backend/tests/conftest.py with test fixtures for two users
- [X] T069 [P] Create backend/tests/integration/test_user_isolation.py (P1 integration test)
- [X] T070 [P] Test: User A creates tasks
- [X] T071 [P] Test: User B creates tasks
- [X] T072 [P] Test: Verify User A only sees their tasks (GET /tasks returns only user A's data)
- [X] T073 [P] Test: Verify User B only sees their tasks (GET /tasks returns only user B's data)
- [X] T074 [P] Test: Attempt User A accessing User B's task ID (expect 404 or 403)
- [X] T075 [P] Test: Attempt User B deleting User A's task (expect 404 or 403)
- [X] T076 [P] Test: Verify zero data leakage across all endpoints

**Checkpoint**: At this point, User Story 1 (Authentication) should have complete integration tests

---

## Phase 13: Backend Entry Point & Documentation

**Purpose**: Create backend/main.py entry point and configure OpenAPI documentation

- [X] T077 Create backend/main.py FastAPI application entry point
- [X] T078 Configure CORS for frontend API access
- [X] T079 Configure all routes under /api/v1/ prefix
- [X] T080 Add OpenAPI/Swagger documentation at /docs endpoint
- [X] T081 Create backend/README.md with quickstart instructions

**Checkpoint**: Backend entry point and documentation complete

---

## Phase 14: Frontend Configuration & Polish

**Purpose**: Finalize frontend configuration, add error boundaries, and ensure mobile responsiveness

- [X] T082 Add error boundary components for graceful error handling
- [X] T083 Configure TypeScript strict mode in tsconfig.json
- [X] T084 Verify Tailwind mobile-first responsive design
- [X] T085 Add 404 and 401 error pages for API failures
- [X] T086 Create frontend/package.json scripts (dev, build, start)
- [X] T087 Create frontend/README.md with quickstart instructions

**Checkpoint**: Frontend configuration and polish complete

---

## Phase 15: Database Initialization & Migrations

**Purpose**: Initialize Neon database schema using agentic tools and create migrations

- [X] T088 Use Neon MCP tool to create Task table schema in Neon database
- [X] T089 Verify user_id index creation for query performance
- [X] T090 Test Task model table creation with SQLModel
- [X] T091 Create database migration script using Neon MCP tools
- [X] T092 Test database connection string configuration
- [X] T093 Verify Neon database tables and structure match SQLModel definition

**Checkpoint**: Neon database initialized and schema deployed

---

## Phase 16: Integration & End-to-End Testing

**Purpose**: Verify full-stack integration and end-to-end user flows work correctly

- [X] T094 Test sign up flow end-to-end (frontend → Better Auth → backend verification)
- [X] T095 Test sign in flow end-to-end (frontend → Better Auth → JWT → API)
- [X] T096 Test task creation flow (frontend → API → database → frontend display)
- [X] T097 Test task completion flow (frontend toggle → API → database → frontend update)
- [X] T098 Test task deletion flow (frontend delete → API → database → frontend removal)
- [X] T099 Verify real-time polling updates work across browser tabs
- [X] T100 Verify mobile responsiveness on tablet and phone screens
- [X] T101 Verify all API endpoints return correct HTTP status codes per OpenAPI spec

**Checkpoint**: Full-stack integration verified, ready for deployment

---

## Phase 17: Environment Configuration

**Purpose**: Set up all required environment variables for local development

- [X] T102 Create backend/.env with NEON_CONNECTION_STRING and BETTER_AUTH_SECRET placeholders
- [X] T103 Create backend/.env.example with documentation for required variables
- [X] T104 Create frontend/.env.local with BETTER_AUTH_SECRET and NEXT_PUBLIC_API_URL placeholders
- [X] T105 Create frontend/.env.local.example with documentation for required variables
- [X] T106 Update quickstart.md with environment setup instructions

**Checkpoint**: Environment configuration complete

---

## Phase 18: Polish & Cross-Cutting Concerns

**Purpose**: Final improvements that affect multiple user stories

- [X] T107 Add loading skeletons for better perceived performance
- [X] T108 Add transition animations for task state changes
- [X] T109 Optimize bundle size and performance
- [X] T110 Add accessibility attributes (ARIA labels, keyboard navigation)
- [X] T111 Security hardening (HTTPS verification, secure cookie configuration)
- [X] T112 Update all documentation to reflect final implementation

**Checkpoint**: Production-ready with polish and cross-cutting improvements

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1 (Setup - Backend)**: No dependencies - can start immediately
- **Phase 2 (Database & Neon)**: Depends on Phase 1 completion
- **Phase 3 (Auth & Middleware)**: Can start in parallel with Phase 2 (different files)
- **Phase 4 (API Endpoints)**: Depends on Phase 2 and Phase 3 completion
- **Phase 5 (Frontend Scaffolding)**: No dependencies - can start in parallel with Phase 1
- **Phase 6 (UI Components)**: Depends on Phase 5 completion
- **Phase 7 (Frontend Auth)**: Depends on Phase 5 completion - needs API client first
- **Phase 8 (User Story 1)**: Depends on Phase 7 completion
- **Phase 9 (User Story 2)**: Depends on Phase 4, Phase 6, Phase 7 completion
- **Phase 10 (User Story 3)**: Depends on Phase 4, Phase 6 completion - can start in parallel with Phase 9
- **Phase 11 (User Story 4)**: Depends on Phase 9, Phase 10 completion - can start in parallel with Phase 10
- **Phase 12 (User Isolation Tests)**: Depends on Phase 2, Phase 4 completion
- **Phase 13 (Backend Entry Point)**: Depends on Phase 4 completion
- **Phase 14 (Frontend Configuration)**: Depends on Phase 11 completion
- **Phase 15 (Database Initialization)**: Depends on Phase 2 completion
- **Phase 16 (Integration Testing)**: Depends on Phase 8, Phase 11, Phase 13, Phase 15 completion
- **Phase 17 (Environment Config)**: Depends on Phase 15 completion
- **Phase 18 (Polish)**: Depends on Phase 16 completion

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Phase 7 (Frontend Auth) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Phase 4 (API Endpoints), Phase 6 (UI Components), Phase 7 completion
- **User Story 3 (P3)**: Can start after Phase 4 (API Endpoints), Phase 6 completion - May integrate with US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Phase 9, Phase 10 completion - Depends on real-time polling functionality

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models/services before endpoints
- Services before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks in Phase 1 and Phase 5 can run in parallel
- Phase 2 and Phase 3 can run in parallel (different files)
- Phase 6 tasks can run in parallel with Phase 1
- Once API endpoints (Phase 4) are complete, US2, US3, US4 can be worked on in parallel
- Models and UI components within stories marked [P] can run in parallel
- User Stories 2, 3, 4 can be worked on in parallel by different team members

---

## Parallel Example: User Story 2

```bash
# Launch all models for User Story 2 together:
Task: "Create EmptyState.tsx component"
Task: "Add validation for empty task titles in page.tsx"
```

---

## Implementation Strategy

### MVP First (User Stories 1+2 Only)

1. Complete Phase 1: Setup (Backend)
2. Complete Phase 5: Setup (Frontend)
3. Complete Phase 2: Database & Neon
4. Complete Phase 3: Auth & Middleware
5. Complete Phase 4: API Endpoints
6. Complete Phase 6: UI Components
7. Complete Phase 7: Frontend Auth (User Story 1)
8. Complete Phase 9: User Story 2 (Task Creation and Viewing)
9. **STOP and VALIDATE**: Test User Stories 1 AND 2 independently
10. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup Phases (1, 5), Foundational (2, 3, 4), Infrastructure (6, 7) → Foundation ready
2. Add User Story 1 (Authentication) → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 (Task Creation) → Test independently → Deploy/Demo
4. Add User Story 3 (Task Management) → Test independently → Deploy/Demo
5. Add User Story 4 (Real-Time) → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup Phases (1, 5) and Foundational (2, 3, 4) together
2. Once Foundational is done:
   - Developer A: Phase 6 (UI Components) + Phase 7 (Frontend Auth) + User Story 1
   - Developer B: Phase 9 (User Story 2)
   - Developer C: Phase 10 (User Story 3)
3. Stories complete and integrate independently
4. Integration tests and polish completed by team

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- User Isolation Tests (Phase 12) are critical for P1 security requirement
- All backend routes must be under /api/v1/ prefix
- All API requests must include JWT in Authorization header
- Neon MCP tools will be used for database initialization
- Frontend uses npm, backend uses uv for package management
