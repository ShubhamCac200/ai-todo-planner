from datetime import datetime, timezone
from app.extensions import db


class Task(db.Model):
    """Represents a single todo task in the `tasks` table."""

    __tablename__ = "tasks"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True, default="")
    priority = db.Column(db.String(20), nullable=False, default="medium")
    category = db.Column(db.String(50), nullable=True)
    deadline = db.Column(db.DateTime, nullable=True)
    is_completed = db.Column(db.Boolean, nullable=False, default=False)
    created_at = db.Column(
        db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc)
    )
    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    # One-to-many relationship: one Task can have many Subtasks.
    # cascade="all, delete-orphan" deletes subtasks automatically when their parent Task is deleted.
    subtasks = db.relationship(
        "Subtask", back_populates="task", cascade="all, delete-orphan"
    )

    def __init__(
        self,
        title: str,
        description: str = "",
        priority: str = "medium",
        category: str | None = None,
        deadline: datetime | None = None,
        is_completed: bool = False,
    ) -> None:
        self.title = title
        self.description = description
        self.priority = priority
        self.category = category
        self.deadline = deadline
        self.is_completed = is_completed

    def to_dict(self) -> dict:
        """Convert this Task object into a JSON-serializable dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description or "",
            "priority": self.priority,
            "category": self.category,
            "deadline": self.deadline.isoformat() if self.deadline else None,
            "is_completed": self.is_completed,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "subtasks": [subtask.to_dict() for subtask in self.subtasks],
        }

    def __repr__(self) -> str:
        return f"<Task id={self.id} title={self.title!r} completed={self.is_completed}>"


class Subtask(db.Model):
    """Represents a smaller step belonging to a parent Task."""

    __tablename__ = "subtasks"

    id = db.Column(db.Integer, primary_key=True)
    task_id = db.Column(db.Integer, db.ForeignKey("tasks.id"), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    is_completed = db.Column(db.Boolean, nullable=False, default=False)

    task = db.relationship("Task", back_populates="subtasks")

    def __init__(self, title: str, task_id: int | None = None, is_completed: bool = False) -> None:
        self.title = title
        if task_id is not None:
            self.task_id = task_id
        self.is_completed = is_completed

    def to_dict(self) -> dict:
        """Convert this Subtask object into a JSON-serializable dictionary."""
        return {
            "id": self.id,
            "task_id": self.task_id,
            "title": self.title,
            "is_completed": self.is_completed,
        }

    def __repr__(self) -> str:
        return f"<Subtask id={self.id} task_id={self.task_id} title={self.title!r}>"
