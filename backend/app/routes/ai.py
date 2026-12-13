from flask import Blueprint, jsonify, request

from app.extensions import db
from app.models import Task
from app.services.ai_service import (
    generate_daily_schedule,
    suggest_category,
    suggest_priority,
    suggest_subtasks,
)
from app.utils.validators import (
    require_json,
    validate_non_empty_string,
    validate_optional_string,
)

ai_bp = Blueprint("ai", __name__, url_prefix="/api/ai")


@ai_bp.route("/suggest-priority", methods=["POST"])
def ai_suggest_priority():
    """Suggest a task priority and explain why (does not modify the database)."""
    data = require_json(request)
    title = validate_non_empty_string(data, "title", max_length=200)
    description = validate_optional_string(data, "description", max_length=2000) or ""

    suggestion = suggest_priority(title, description)
    return jsonify(suggestion), 200


@ai_bp.route("/categorize", methods=["POST"])
def ai_categorize():
    """Suggest a category for a task (does not modify the database)."""
    data = require_json(request)
    title = validate_non_empty_string(data, "title", max_length=200)
    description = validate_optional_string(data, "description", max_length=2000) or ""

    suggestion = suggest_category(title, description)
    return jsonify(suggestion), 200


@ai_bp.route("/breakdown", methods=["POST"])
def ai_breakdown():
    """Break a large task into smaller subtasks (does not modify the database)."""
    data = require_json(request)
    title = validate_non_empty_string(data, "title", max_length=200)
    description = validate_optional_string(data, "description", max_length=2000) or ""

    suggestion = suggest_subtasks(title, description)
    return jsonify(suggestion), 200


@ai_bp.route("/daily-schedule", methods=["POST"])
def ai_daily_schedule():
    """Generate a time-blocked daily schedule from incomplete tasks in SQLite."""
    pending_tasks = (
        db.session.query(Task)
        .filter(Task.is_completed.is_(False))
        .order_by(Task.created_at.desc())
        .all()
    )

    if not pending_tasks:
        return jsonify({
            "summary": "You have no pending tasks to schedule today!",
            "schedule": [],
        }), 200

    task_summaries = [
        {
            "id": t.id,
            "title": t.title,
            "priority": t.priority,
            "category": t.category,
            "deadline": t.deadline.isoformat() if t.deadline else None,
        }
        for t in pending_tasks
    ]
    plan = generate_daily_schedule(task_summaries)
    return jsonify(plan), 200
