# Todo App Backend

FastAPI backend for the Todo Application, featuring user isolation and Neon PostgreSQL integration.

## Prerequisites

- Python 3.13+
- [uv](https://github.com/astral-sh/uv) (recommended) or pip

## Environment Setup

Create a `.env` file in this directory with the following variables:

```env
NEON_CONNECTION_STRING=postgresql+psycopg://user:password@host/dbname?sslmode=require
BETTER_AUTH_SECRET=your_better_auth_secret_here
```

## Installation

Using `uv`:
```bash
uv sync
```

Using `pip`:
```bash
pip install -r requirements.txt
```

## Running the Application

```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`.

## API Documentation

- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

## Core Features

- **User Isolation**: All tasks are linked to a `user_id` extracted from a JWT.
- **Neon PostgreSQL**: Integrated with Neon for serverless Postgres.
- **OpenAPI**: Fully documented RESTful endpoints under `/api/v1`.

## Development

### Run Tests

```bash
uv run python verify_isolation.py
```
