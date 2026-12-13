from flask import Blueprint, jsonify, request
from app.utils.validators import require_json, validate_non_empty_string

health_bp = Blueprint("health", __name__, url_prefix="/api")


@health_bp.route("/health", methods=["GET"])
def health_check():
    """Verify that the Flask server is running and reachable."""
    return jsonify({
        "status": "ok",
        "message": "AI Todo & Daily Planner API is running",
    }), 200


@health_bp.route("/health/echo", methods=["POST"])
def echo_message():
    """Practice endpoint: accepts JSON, validates input, and returns it."""
    data = require_json(request)
    message = validate_non_empty_string(data, "message", max_length=200)

    return jsonify({
        "received": message,
        "length": len(message),
    }), 200
