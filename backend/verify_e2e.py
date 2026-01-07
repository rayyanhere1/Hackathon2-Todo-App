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

def verify_e2e():
    print("Starting Full-Stack E2E Flow Verification...")

    # 1. Setup DB
    SQLModel.metadata.create_all(engine)

    def get_db_override():
        with Session(engine) as session:
            yield session

    app = main.app
    app.dependency_overrides[get_db] = get_db_override
    client = TestClient(app)

    # Use a test user ID to simulate authenticated session
    test_user = "e2e_test_user_789"
    app.dependency_overrides[get_current_user_id] = lambda: test_user

    try:
        # --- HEALTH CHECK ---
        print("Checking health endpoint...")
        resp = client.get("/api/v1/health")
        assert resp.status_code == 200
        assert resp.json()["status"] == "ok"

        # --- TASK CREATION ---
        print("Testing task creation flow...")
        titles = ["Finish E2E tests", "Update documentation", "Push to main"]
        task_ids = []
        for title in titles:
            resp = client.post("/api/v1/tasks/", json={"title": title})
            assert resp.status_code == 201
            task = resp.json()
            assert task["title"] == title
            assert task["is_completed"] is False
            assert task["user_id"] == test_user
            task_ids.append(task["id"])

        # --- TASK VIEWING ---
        print("Testing task listing and ordering...")
        resp = client.get("/api/v1/tasks/")
        assert resp.status_code == 200
        tasks = resp.json()
        assert len(tasks) == 3
        # Should be ordered by created_at DESC (newest first)
        assert tasks[0]["title"] == "Push to main"

        # --- TASK COMPLETION ---
        print("Testing task completion toggle...")
        target_id = task_ids[0] # "Finish E2E tests" originally, but Push to main is index 0 in list
        # Actually task_ids[0] is the first created (Finish E2E tests)
        resp = client.patch(f"/api/v1/tasks/{target_id}", json={"is_completed": True})
        assert resp.status_code == 200
        assert resp.json()["is_completed"] is True

        # --- TASK DELETION ---
        print("Testing task deletion flow...")
        resp = client.delete(f"/api/v1/tasks/{target_id}")
        assert resp.status_code == 204

        # Verify removal
        resp = client.get(f"/api/v1/tasks/")
        assert len(resp.json()) == 2

        # Verify 404 for deleted task
        resp = client.patch(f"/api/v1/tasks/{target_id}", json={"is_completed": False})
        assert resp.status_code == 404

        print("E2E Flow Verification PASSED!")

    finally:
        app.dependency_overrides.clear()
        SQLModel.metadata.drop_all(engine)

if __name__ == "__main__":
    verify_e2e()
