# Quickstart: Full-Stack Todo Web App

**Feature**: [spec.md](./spec.md)
**Plan**: [plan.md](./plan.md)

## Environment Setup

### 1. Prerequisites
- **Python 3.13+** installed
- **Node.js 18+** and **npm** installed
- **uv** (Python package manager) installed

### 2. Environment Configuration
1. **Backend Configuration**:
   ```bash
   cd backend
   cp .env.example .env
   # Edit .env and add your NEON_CONNECTION_STRING and BETTER_AUTH_SECRET
   ```

2. **Frontend Configuration**:
   ```bash
   cd frontend
   cp .env.local.example .env.local
   # Edit .env.local and ensure BETTER_AUTH_SECRET matches backend
   ```

### 3. Backend Setup
```bash
cd backend
uv venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
uv pip install -e .
```

### 4. Frontend Setup
```bash
cd frontend
npm install
```

### 5. Database Setup (Neon)
1. Ensure `NEON_CONNECTION_STRING` is configured in `backend/.env`
2. Database tables will be created automatically on first run:
   ```bash
   # The init_db() function in main.py will create tables if they don't exist
   uvicorn main:app --reload --port 8000
   ```

### 6. Authentication Setup (Better Auth)
1. Ensure `BETTER_AUTH_SECRET` is the same in both `frontend/.env.local` and `backend/.env`
2. Configure Better Auth options in `frontend/src/app/api/auth/[...nextauth]/route.ts`

## Local Development

### Running the Backend (FastAPI)
```bash
cd backend
uvicorn main:app --reload --port 8000
```
API Documentation: [http://localhost:8000/docs](http://localhost:8000/docs)

### Running the Frontend (Next.js)
```bash
cd frontend
npm run dev
```
Application: [http://localhost:3000](http://localhost:3000)

## Validation

### 1. API Health Check
```bash
curl http://localhost:8000/api/v1/health
```

### 2. Integration Tests
```bash
cd backend
pytest tests/integration/test_user_isolation.py
```

### 3. Frontend Linting
```bash
cd frontend
npm run lint
```
