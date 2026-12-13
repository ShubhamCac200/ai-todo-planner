import pytest
from app import create_app
from app.extensions import db


@pytest.fixture
def client():
    """Create a Flask test client backed by an isolated in-memory SQLite DB."""
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
    })
    with app.test_client() as client:
        yield client
    with app.app_context():
        db.session.remove()
        db.drop_all()


def test_create_task_minimal(client):
    response = client.post("/api/tasks", json={"title": "Buy groceries"})
    assert response.status_code == 201
    task = response.get_json()["task"]
    assert task["id"] == 1
    assert task["title"] == "Buy groceries"
    assert task["priority"] == "medium"
    assert task["is_completed"] is False


def test_create_task_full_fields(client):
    payload = {
        "title": "  Finish Flask CRUD  ",
        "description": "Build and test POST /api/tasks",
        "priority": "HIGH",
        "category": "Study",
        "deadline": "2026-12-20T18:00:00",
    }
    response = client.post("/api/tasks", json=payload)
    assert response.status_code == 201
    task = response.get_json()["task"]
    assert task["title"] == "Finish Flask CRUD"
    assert task["description"] == "Build and test POST /api/tasks"
    assert task["priority"] == "high"
    assert task["category"] == "Study"
    assert task["deadline"] == "2026-12-20T18:00:00"


def test_create_task_missing_title_returns_400(client):
    response = client.post("/api/tasks", json={"priority": "high"})
    assert response.status_code == 400
    assert response.get_json()["error"] == "Validation Error"


def test_create_task_invalid_priority_returns_400(client):
    response = client.post("/api/tasks", json={"title": "Test", "priority": "urgent"})
    assert response.status_code == 400
    assert "priority" in response.get_json()["message"]


def test_create_task_invalid_deadline_returns_400(client):
    response = client.post("/api/tasks", json={"title": "Test", "deadline": "next-tuesday"})
    assert response.status_code == 400
    assert "deadline" in response.get_json()["message"]


def test_list_tasks_empty(client):
    response = client.get("/api/tasks")
    assert response.status_code == 200
    data = response.get_json()
    assert data["tasks"] == []
    assert data["count"] == 0


def test_list_tasks_and_filters(client):
    client.post("/api/tasks", json={"title": "Task A", "priority": "low", "category": "Home"})
    client.post("/api/tasks", json={"title": "Task B", "priority": "high", "category": "Work"})

    # All tasks (newest first)
    all_res = client.get("/api/tasks")
    assert all_res.status_code == 200
    all_data = all_res.get_json()
    assert all_data["count"] == 2
    assert all_data["tasks"][0]["title"] == "Task B"

    # Filter by priority
    high_res = client.get("/api/tasks?priority=high")
    assert high_res.status_code == 200
    assert high_res.get_json()["count"] == 1
    assert high_res.get_json()["tasks"][0]["title"] == "Task B"

    # Filter by invalid priority
    bad_res = client.get("/api/tasks?priority=urgent")
    assert bad_res.status_code == 400


def test_get_single_task_and_404(client):
    create_res = client.post("/api/tasks", json={"title": "Single Task"})
    task_id = create_res.get_json()["task"]["id"]

    res = client.get(f"/api/tasks/{task_id}")
    assert res.status_code == 200
    assert res.get_json()["task"]["title"] == "Single Task"

    not_found = client.get("/api/tasks/999")
    assert not_found.status_code == 404
    assert not_found.get_json()["error"] == "Not Found"


def test_update_task(client):
    create_res = client.post("/api/tasks", json={"title": "Old Title", "priority": "low"})
    task_id = create_res.get_json()["task"]["id"]

    update_res = client.put(
        f"/api/tasks/{task_id}",
        json={"title": "New Title", "priority": "high", "category": "Work"},
    )
    assert update_res.status_code == 200
    updated = update_res.get_json()["task"]
    assert updated["title"] == "New Title"
    assert updated["priority"] == "high"
    assert updated["category"] == "Work"

    bad_update = client.put(f"/api/tasks/{task_id}", json={"is_completed": "yes"})
    assert bad_update.status_code == 400


def test_delete_task(client):
    create_res = client.post("/api/tasks", json={"title": "To Be Deleted"})
    task_id = create_res.get_json()["task"]["id"]

    del_res = client.delete(f"/api/tasks/{task_id}")
    assert del_res.status_code == 200

    get_res = client.get(f"/api/tasks/{task_id}")
    assert get_res.status_code == 404


def test_toggle_task_complete(client):
    create_res = client.post("/api/tasks", json={"title": "Toggle Me"})
    task_id = create_res.get_json()["task"]["id"]

    patch1 = client.patch(f"/api/tasks/{task_id}/complete")
    assert patch1.status_code == 200
    assert patch1.get_json()["task"]["is_completed"] is True

    patch2 = client.patch(f"/api/tasks/{task_id}/complete")
    assert patch2.status_code == 200
    assert patch2.get_json()["task"]["is_completed"] is False


