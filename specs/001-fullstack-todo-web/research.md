# Research: Full-Stack Todo Web App

**Feature**: [spec.md](./spec.md)
**Plan**: [plan.md](./plan.md)

## Overview

All technical decisions were informed by constitution (version 2.0.0) and feature specification. No external research was required as technology choices are explicitly mandated by the constitution.

## Technical Decisions

### 1. Database: Neon Serverless PostgreSQL

**Decision**: Use Neon Serverless PostgreSQL as the data persistence layer.

**Rationale**:
- Mandated by constitution (Principle III)
- Neon provides serverless PostgreSQL with automatic scaling
- Zero cold starts and built-in connection pooling
- Supports Python FastAPI integration via standard PostgreSQL drivers
- Automatic backups and point-in-time recovery

**Alternatives Considered**:
| Alternative | Rejected Because |
|-------------|-------------------|
| Traditional PostgreSQL with self-hosted VPS | Violates constitution - not serverless |
| SQLite | Not serverless, no multi-user support |
| MongoDB | Not mandated by constitution (requires SQL) |

**Implementation Notes**:
- Neon MCP tools will be used for schema migrations
- Connection string via `NEON_CONNECTION_STRING` environment variable
- Use SQLModel for ORM layer

---

### 2. Frontend Authentication: Better Auth

**Decision**: Use Better Auth for Next.js client-side authentication.

**Rationale**:
- Mandated by constitution (Principle III)
- Better Auth provides serverless authentication
- Built-in session management for Next.js App Router
- Integrates with Neon Auth for seamless user management
- Supports email/password authentication out-of-the-box

**Alternatives Considered**:
| Alternative | Rejected Because |
|-------------|-------------------|
| Custom auth implementation | Violates constitution - Better Auth mandated |
| NextAuth.js | Better Auth explicitly mandated by constitution |
| Clerk/Auth0 | Better Auth mandated by constitution |

**Implementation Notes**:
- Configure via `frontend/src/app/api/auth/[...nextauth]/route.ts`
- JWT token passed to FastAPI via `Authorization: Bearer <token>` header
- Store token in HTTP-only cookie for security
- Use `BETTER_AUTH_SECRET` environment variable

---

### 3. Backend Framework: FastAPI with SQLModel

**Decision**: Use FastAPI framework with SQLModel ORM for backend API.

**Rationale**:
- Mandated by constitution (Principle III)
- FastAPI provides async support for high performance
- Automatic OpenAPI/Swagger documentation
- Type-safe route definitions
- SQLModel combines Pydantic models with SQLAlchemy ORM

**Alternatives Considered**:
| Alternative | Rejected Because |
|-------------|-------------------|
| Django REST Framework | Not mandated stack (requires different structure) |
| Flask | Not mandated stack, less modern features |
| Express.js | Not Python as mandated by constitution |

**Implementation Notes**:
- All routes under `/api/v1/` prefix (constitution requirement)
- JWT middleware for authentication
- Dependency injection for database sessions
- Async functions for I/O operations

---

### 4. Real-Time Updates: Client-Side Polling

**Decision**: Use client-side polling for real-time task updates (initial implementation).

**Rationale**:
- Feature requirement (US4) for real-time task updates
- Polling is simpler to implement for MVP
- Avoids WebSocket infrastructure complexity for initial release
- Can optimize to WebSockets in future if needed

**Alternatives Considered**:
| Alternative | Rejected Because |
|-------------|-------------------|
| Server-Sent Events (SSE) | More complex than needed for MVP |
| WebSockets | Deferred - can add in later phase if polling insufficient |
| WebRTC | Over-engineered for simple task updates |

**Implementation Notes**:
- Client-side `setInterval` every 5 seconds
- Fetch tasks from `/api/v1/tasks` endpoint
- Compare with local state and update React components
- Optimized using React hooks (`useEffect`, `useCallback`)
- Future: Replace with WebSockets for true server push

---

### 5. Monorepo Structure: Strict Separation

**Decision**: Use monorepo with strict `/frontend/` and `/backend/` separation.

**Rationale**:
- Mandated by constitution (Principle IV)
- Enables independent frontend and backend development
- Independent deployment and scaling
- Each subproject maintains its own dependency tree

**Alternatives Considered**:
| Alternative | Rejected Because |
|-------------|-------------------|
| Single repository with mixed code | Violates constitution - no separation |
| Multiple repositories | Violates monorepo principle |
| Turborepo | Over-engineering for 2 subprojects |

**Implementation Notes**:
- `/frontend/` uses `npm` for package management
- `/backend/` uses `uv` for package management
- No cross-boundary imports except through API contracts
- Shared types defined at monorepo root if needed

---

## Configuration Requirements

### Environment Variables

**Backend (`.env`)**:
- `NEON_CONNECTION_STRING`: Neon PostgreSQL connection string
- `BETTER_AUTH_SECRET`: Secret for JWT verification
- `DATABASE_URL`: Alternative to NEON_CONNECTION_STRING

**Frontend (`.env.local`)**:
- `BETTER_AUTH_SECRET`: Secret for Better Auth
- `NEXT_PUBLIC_API_URL`: Backend API URL (e.g., `http://localhost:8000/api/v1`)
- `NEXT_PUBLIC_APP_URL`: Frontend application URL

---

## Testing Strategy

### P1 Integration Tests (User Isolation)
- Create two test users (User A, User B)
- Verify User A only sees their tasks
- Verify User B only sees their tasks
- Attempt User A accessing User B's task (expect 404/403)
- Attempt User B deleting User A's task (expect 404/403)

### Backend Tests
- Unit tests for `task_service.py` business logic
- Contract tests for all API endpoints
- JWT middleware tests (valid, expired, invalid tokens)

### Frontend Tests
- Component unit tests (vitest) for Navbar, TaskCard, TaskForm
- Integration tests for task creation flow
- Authentication flow tests

---

## Security Considerations

### User Isolation
- All database queries MUST filter by `user_id` from JWT
- API endpoints MUST validate ownership before operations
- Database foreign key constraints enforce referential integrity

### Authentication
- JWT verification uses `BETTER_AUTH_SECRET` (no external calls)
- Tokens expire after configurable period (e.g., 7 days)
- HTTPS required in production

---

## Performance Targets

- API response time: <200ms p95
- Task creation to visibility: <1 second
- Concurrent users: 1,000 without degradation
- Real-time update latency: <1 second (polling interval)
