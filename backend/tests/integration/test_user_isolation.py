import pytest
from fastapi.testclient import TestClient
from ..conftest import override_user
from ..src.api.dependencies import get_current_user_id
from ..main import app

def test_user_isolation(client: TestClient, user_a_id: str, user_b_id: str):
    # 1. User A creates a task
    app.dependency_overrides[get_current_user_id] = override_user(user_a_id)
    response = client.post("/api/v1/tasks/", json={"title": "User A Task"})
    assert response.status_code == 201
    task_a = response.json()
    task_a_id = task_a["id"]

    # 2. User B creates a task
    app.dependency_overrides[get_current_user_id] = override_user(user_b_id)
    response = client.post("/api/v1/tasks/", json={"title": "User B Task"})
    assert response.status_code == 201
    task_b = response.json()

    # 3. Verify User A only sees their task
    app.dependency_overrides[get_current_user_id] = override_user(user_a_id)
    response = client.get("/api/v1/tasks/")
    assert response.status_code == 200
    tasks = response.json()
    assert len(tasks) == 1
    assert tasks[0]["title"] == "User A Task"
    assert tasks[0]["user_id"] == user_a_id

    # 4. Verify User B only sees their task
    app.dependency_overrides[get_current_user_id] = override_user(user_b_id)
    response = client.get("/api/v1/tasks/")
    assert response.status_code == 200
    tasks = response.json()
    assert len(tasks) == 1
    assert tasks[0]["title"] == "User B Task"
    assert tasks[0]["user_id"] == user_b_id

    # 5. Attempt User B accessing User A's task ID (expect 403 or 404 depending on implementation)
    # Our implementation in tasks.py:46 raises 403 for ownership mismatch
    app.dependency_overrides[get_current_user_id] = override_user(user_b_id)
    response = client.patch(f"/api/v1/tasks/{task_a_id}", json={"is_completed": True})
    assert response.status_code == 403
    assert response.json()["detail"] == "Not authorized to access this task"

    # 6. Attempt User B deleting User A's task (expect 403)
    response = client.delete(f"/api/v1/tasks/{task_a_id}")
    assert response.status_code == 403
    assert response.json()["detail"] == "Not authorized to access this task"

    # 7. Cleanup is handled by session fixture (memory db drop)
