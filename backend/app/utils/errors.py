from flask import jsonify


class ValidationError(Exception):
    """Raised when incoming request data fails validation."""

    def __init__(self, message: str, status_code: int = 400):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


class NotFoundError(Exception):
    """Raised when a requested database record does not exist."""

    def __init__(self, message: str = "The requested resource was not found."):
        super().__init__(message)
        self.message = message


class AIServiceError(Exception):
    """Raised when the external LLM API fails or returns invalid output."""

    def __init__(self, message: str = "AI service is currently unavailable.", status_code: int = 503):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


def register_error_handlers(app):
    """Register global JSON error handlers on the Flask application."""

    @app.errorhandler(ValidationError)
    def handle_validation_error(error):
        return jsonify({"error": "Validation Error", "message": error.message}), error.status_code

    @app.errorhandler(NotFoundError)
    def handle_not_found_error(error):
        return jsonify({"error": "Not Found", "message": error.message}), 404

    @app.errorhandler(AIServiceError)
    def handle_ai_service_error(error):
        return jsonify({"error": "AI Service Error", "message": error.message}), error.status_code

    @app.errorhandler(400)
    def handle_bad_request(error):
        return jsonify({"error": "Bad Request", "message": "Invalid request payload."}), 400

    @app.errorhandler(404)
    def handle_not_found(error):
        return jsonify({"error": "Not Found", "message": "The requested resource was not found."}), 404

    @app.errorhandler(405)
    def handle_method_not_allowed(error):
        return jsonify({"error": "Method Not Allowed", "message": "HTTP method not allowed for this endpoint."}), 405

    @app.errorhandler(500)
    def handle_internal_error(error):
        return jsonify({"error": "Internal Server Error", "message": "An unexpected error occurred."}), 500
