from flask import Flask
from flask_cors import CORS

from app.config import Config
from app.extensions import db
from app.routes.ai import ai_bp
from app.routes.health import health_bp
from app.routes.tasks import tasks_bp
from app.utils.errors import register_error_handlers


def create_app(test_config: dict | None = None) -> Flask:
    """Application factory that creates and configures the Flask app."""
    app = Flask(__name__)
    app.config.from_object(Config)

    if test_config:
        app.config.update(test_config)

    # Allow the Next.js frontend to make cross-origin requests to this API
    CORS(app, resources={r"/api/*": {"origins": app.config["CORS_ORIGINS"]}})

    # Initialize SQLAlchemy with this Flask app and create missing tables
    db.init_app(app)
    with app.app_context():
        from app import models  # noqa: F401 - ensures models are registered before create_all()
        db.create_all()

    # Register global JSON error handlers and route blueprints
    register_error_handlers(app)
    app.register_blueprint(health_bp)
    app.register_blueprint(tasks_bp)
    app.register_blueprint(ai_bp)

    return app
