from flask import Blueprint, jsonify, request

from app.extensions import db
from app.models import Subtask, Task
from app.utils.errors import NotFoundError, ValidationError
from app.utils.validators import (
    VALID_PRIORITIES,
    require_json,
    validate_deadline,
    validate_non_empty_string,
    validate_optional_string,
    validate_priority,
)

tasks_bp = Blueprint("tasks", __name__, url_prefix="/api/tasks")


def _get_task_or_404(task_id: int) -> Task:
    """Fetch a Task by primary key or raise NotFoundError (404)."""
    task = db.session.get(Task, task_id)
    if task is None:
        raise NotFoundError(f"Task with id {task_id} was not found.")
    return task


@tasks_bp.route("", methods=["GET"])
def list_tasks():
    """Return all tasks from SQLite, with optional query filters."""
    query = db.session.query(Task)

    priority = request.args.get("priority")
    if priority:
        normalized_priority = priority.strip().lower()
        if normalized_priority not in VALID_PRIORITIES:
            allowed = ", ".join(sorted(VALID_PRIORITIES))
            raise ValidationError(f"'priority' filter must be one of: {allowed}.")
        query = query.filter(Task.priority == normalized_priority)

    completed = request.args.get("completed")
    if completed is not None:
        normalized_completed = completed.strip().lower()
        if normalized_completed == "true":
            query = query.filter(Task.is_completed.is_(True))
        elif normalized_completed == "false":
            query = query.filter(Task.is_completed.is_(False))
        else:
            raise ValidationError("'completed' filter must be 'true' or 'false'.")

    category = request.args.get("category")
    if category:
        query = query.filter(Task.category == category.strip())

    tasks = query.order_by(Task.created_at.desc(), Task.id.desc()).all()
    return jsonify({"tasks": [task.to_dict() for task in tasks], "count": len(tasks)}), 200


@tasks_bp.route("", methods=["POST"])
def create_task():
    """Create a new task and save it to SQLite."""
    data = require_json(request)

    title = validate_non_empty_string(data, "title", max_length=200)
    description = validate_optional_string(data, "description", max_length=2000) or ""
    priority = validate_priority(data.get("priority"))
    category = validate_optional_string(data, "category", max_length=50)
    deadline = validate_deadline(data.get("deadline"))

    task = Task(
        title=title,
        description=description,
        priority=priority,
        category=category,
        deadline=deadline,
    )

    db.session.add(task)
    db.session.commit()

    return jsonify({"task": task.to_dict()}), 201


@tasks_bp.route("/<int:task_id>", methods=["GET"])
def get_task(task_id: int):
    """Return a single task by its ID."""
    task = _get_task_or_404(task_id)
    return jsonify({"task": task.to_dict()}), 200


@tasks_bp.route("/<int:task_id>", methods=["PUT"])
def update_task(task_id: int):
    """Update an existing task's fields."""
    task = _get_task_or_404(task_id)
    data = require_json(request)

    if "title" in data:
        task.title = validate_non_empty_string(data, "title", max_length=200)
    if "description" in data:
        task.description = validate_optional_string(data, "description", max_length=2000) or ""
    if "priority" in data:
        task.priority = validate_priority(data.get("priority"))
    if "category" in data:
        task.category = validate_optional_string(data, "category", max_length=50)
    if "deadline" in data:
        task.deadline = validate_deadline(data.get("deadline"))
    if "is_completed" in data:
        if not isinstance(data["is_completed"], bool):
            raise ValidationError("'is_completed' must be a boolean (true or false).")
        task.is_completed = data["is_completed"]

    db.session.commit()
    return jsonify({"task": task.to_dict()}), 200


@tasks_bp.route("/<int:task_id>", methods=["DELETE"])
def delete_task(task_id: int):
    """Delete a task (and its subtasks via cascade)."""
    task = _get_task_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return jsonify({"message": f"Task {task_id} deleted successfully."}), 200


@tasks_bp.route("/<int:task_id>/complete", methods=["PATCH"])
def toggle_task_complete(task_id: int):
    """Toggle a task's completion status (True <-> False)."""
    task = _get_task_or_404(task_id)
    task.is_completed = not task.is_completed
    db.session.commit()
    return jsonify({"task": task.to_dict()}), 200


@tasks_bp.route("/<int:task_id>/subtasks", methods=["POST"])
def add_subtasks(task_id: int):
    """Save user-approved subtasks for an existing task."""
    task = _get_task_or_404(task_id)
    data = require_json(request)

    titles = data.get("subtasks")
    if not isinstance(titles, list) or not titles:
        raise ValidationError("'subtasks' must be a non-empty list of strings.")

    for raw_title in titles:
        if not isinstance(raw_title, str) or not raw_title.strip():
            raise ValidationError("Each subtask title must be a non-empty string.")
        subtask = Subtask(title=raw_title.strip()[:200], task_id=task.id)
        db.session.add(subtask)

    db.session.commit()
    return jsonify({"task": task.to_dict()}), 201
