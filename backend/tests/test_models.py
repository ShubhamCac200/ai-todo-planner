import pytest
from app import create_app
from app.extensions import db
from app.models import Task, Subtask


@pytest.fixture
def app():
    """Create a Flask app configured with an isolated in-memory SQLite database."""
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
    })
    yield app
    with app.app_context():
        db.session.remove()
        db.drop_all()


def test_create_and_query_task(app):
    with app.app_context():
        task = Task(title="Learn SQLAlchemy", priority="high", category="Study")
        db.session.add(task)
        db.session.commit()

        saved = db.session.get(Task, task.id)
        assert saved is not None
        assert saved.title == "Learn SQLAlchemy"
        assert saved.priority == "high"
        assert saved.category == "Study"
        assert saved.is_completed is False
        assert saved.to_dict()["title"] == "Learn SQLAlchemy"


def test_task_subtask_relationship_and_cascade_delete(app):
    with app.app_context():
        task = Task(title="Build Todo App")
        sub1 = Subtask(title="Design database")
        sub2 = Subtask(title="Write models")
        task.subtasks.extend([sub1, sub2])

        db.session.add(task)
        db.session.commit()

        assert len(task.subtasks) == 2
        assert sub1.task_id == task.id

        # Deleting the parent Task should automatically delete its Subtasks
        db.session.delete(task)
        db.session.commit()

        assert db.session.query(Task).count() == 0
        assert db.session.query(Subtask).count() == 0
