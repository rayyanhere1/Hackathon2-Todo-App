from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from src.api.v1.tasks import router as tasks_router
from src.api.v1.auth import router as auth_router
from src.models.db import init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(
    title="Full-Stack Todo Web API",
    description="API for managing personal task lists with user isolation.",
    version="1.0.0",
    lifespan=lifespan
)

# Debug Middleware to see all incoming headers
@app.middleware("http")
async def log_request(request: Request, call_next):
    user_id = request.headers.get("X-User-Id") or request.headers.get("Authorization")
    print(f"DEBUG: {request.method} {request.url.path} | User: {user_id}")
    print(f"DEBUG: Headers: {dict(request.headers)}")
    response = await call_next(request)
    return response

# Standard FastAPI CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "http://localhost:8000", "http://127.0.0.1:8000"],
    allow_credentials=True, # MUST BE TRUE
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
)

@app.get("/api/v1/health")
def health_check():
    return {"status": "ok"}

app.include_router(tasks_router, prefix="/api/v1")
app.include_router(auth_router, prefix="/api/v1")
