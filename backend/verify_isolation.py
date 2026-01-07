import os
import sys
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

# Ensure we can import from src and backend root
sys.path.insert(0, os.path.join(os.getcwd()))
sys.path.insert(0, os.path.join(os.getcwd(), "src"))

import main
from src.api.dependencies import get_db, get_current_user_id

# Setup Test Database
sqlite_url = "sqlite://"
engine = create_engine(
    sqlite_url,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

def verify_isolation():
    print("Starting User Isolation Verification...")

    # 1. Setup DB
    SQLModel.metadata.create_all(engine)

    def get_db_override():
        with Session(engine) as session:
            yield session

    app = main.app
    app.dependency_overrides[get_db] = get_db_override
    client = TestClient(app)

    user_a = "user_a_123"
    user_b = "user_b_456"

    try:
        # --- USER A CREATE ---
        print(f"Adding task for {user_a}...")
        app.dependency_overrides[get_current_user_id] = lambda: user_a
        resp = client.post("/api/v1/tasks/", json={"title": "User A Task"})
        assert resp.status_code == 201
        task_a_id = resp.json()["id"]

        # --- USER B CREATE ---
        print(f"Adding task for {user_b}...")
        app.dependency_overrides[get_current_user_id] = lambda: user_b
        resp = client.post("/api/v1/tasks/", json={"title": "User B Task"})
        assert resp.status_code == 201

        # --- VERIFY USER A LIST ---
        print(f"Verifying {user_a} only sees their tasks...")
        app.dependency_overrides[get_current_user_id] = lambda: user_a
        resp = client.get("/api/v1/tasks/")
        tasks = resp.json()
        assert len(tasks) == 1
        assert tasks[0]["title"] == "User A Task"
        assert tasks[0]["user_id"] == user_a

        # --- VERIFY USER B LIST ---
        print(f"Verifying {user_b} only sees their tasks...")
        app.dependency_overrides[get_current_user_id] = lambda: user_b
        resp = client.get("/api/v1/tasks/")
        tasks = resp.json()
        assert len(tasks) == 1
        assert tasks[0]["title"] == "User B Task"
        assert tasks[0]["user_id"] == user_b

        # --- VERIFY ACCESS CONTROL (FORBIDDEN) ---
        print(f"Verifying {user_b} cannot modify {user_a}'s task...")
        app.dependency_overrides[get_current_user_id] = lambda: user_b
        resp = client.patch(f"/api/v1/tasks/{task_a_id}", json={"is_completed": True})
        assert resp.status_code == 403
        assert resp.json()["detail"] == "Not authorized to access this task"

        print(f"Verifying {user_b} cannot delete {user_a}'s task...")
        resp = client.delete(f"/api/v1/tasks/{task_a_id}")
        assert resp.status_code == 403

        print("Isolation Verification PASSED!")

    finally:
        app.dependency_overrides.clear()
        SQLModel.metadata.drop_all(engine)

if __name__ == "__main__":
    verify_isolation()
