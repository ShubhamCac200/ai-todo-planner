import pytest
from app import create_app
from app.extensions import db


@pytest.fixture
def client():
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "OPENAI_API_KEY": "",
    })
    with app.test_client() as client:
        yield client
    with app.app_context():
        db.session.remove()
        db.drop_all()


def test_ai_without_api_key_returns_503(client):
    res = client.post("/api/ai/suggest-priority", json={"title": "Pay rent"})
    assert res.status_code == 503
    assert res.get_json()["error"] == "AI Service Error"


def test_ai_suggest_priority_mocked(client, monkeypatch):
    monkeypatch.setattr(
        "app.routes.ai.suggest_priority",
        lambda title, desc: {"priority": "high", "reason": "Rent has a strict deadline."},
    )
    res = client.post("/api/ai/suggest-priority", json={"title": "Pay rent"})
    assert res.status_code == 200
    assert res.get_json()["priority"] == "high"


def test_ai_categorize_mocked(client, monkeypatch):
    monkeypatch.setattr(
        "app.routes.ai.suggest_category",
        lambda title, desc: {"category": "Finance", "reason": "Related to bill payment."},
    )
    res = client.post("/api/ai/categorize", json={"title": "Pay rent"})
    assert res.status_code == 200
    assert res.get_json()["category"] == "Finance"


def test_ai_breakdown_and_save_subtasks(client, monkeypatch):
    monkeypatch.setattr(
        "app.routes.ai.suggest_subtasks",
        lambda title, desc: {"subtasks": ["Check balance", "Send transfer"]},
    )
    ai_res = client.post("/api/ai/breakdown", json={"title": "Pay rent"})
    assert ai_res.status_code == 200
    subtasks = ai_res.get_json()["subtasks"]
    assert len(subtasks) == 2

    # User approves and saves subtasks to a task
    task_res = client.post("/api/tasks", json={"title": "Pay rent"})
    task_id = task_res.get_json()["task"]["id"]

    save_res = client.post(f"/api/tasks/{task_id}/subtasks", json={"subtasks": subtasks})
    assert save_res.status_code == 201
    saved_task = save_res.get_json()["task"]
    assert len(saved_task["subtasks"]) == 2
    assert saved_task["subtasks"][0]["title"] == "Check balance"


def test_ai_daily_schedule_empty_and_with_tasks(client, monkeypatch):
    empty_res = client.post("/api/ai/daily-schedule")
    assert empty_res.status_code == 200
    assert empty_res.get_json()["schedule"] == []

    client.post("/api/tasks", json={"title": "Study Flask", "priority": "high"})
    monkeypatch.setattr(
        "app.routes.ai.generate_daily_schedule",
        lambda tasks: {
            "summary": "Focus on high-priority study first.",
            "schedule": [
                {
                    "time_block": "09:00 - 10:00",
                    "task_id": tasks[0]["id"],
                    "title": tasks[0]["title"],
                    "reason": "High priority",
                }
            ],
        },
    )
    res = client.post("/api/ai/daily-schedule")
    assert res.status_code == 200
    assert len(res.get_json()["schedule"]) == 1
