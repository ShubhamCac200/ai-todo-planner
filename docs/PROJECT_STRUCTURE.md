# Project Structure

This document describes the files currently implemented in the repository (updated as each phase is built).

```text
ai-todo-planner/
├── .gitignore
├── README.md
├── docs/
│   ├── ARCHITECTURE.md
│   ├── PROJECT_STRUCTURE.md
│   ├── API_DOCUMENTATION.md
│   ├── FLASK_CONCEPTS.md
│   ├── TESTING.md
│   ├── DEBUGGING.md
│   └── LEARNINGS.md
└── backend/
    ├── .env.example
    ├── requirements.txt
    ├── run.py
    ├── app/
    │   ├── __init__.py
    │   ├── config.py
    │   ├── routes/
    │   │   ├── __init__.py
    │   │   └── health.py
    │   └── utils/
    │       ├── __init__.py
    │       ├── errors.py
    │       └── validators.py
    └── tests/
        ├── __init__.py
        └── test_health.py
```

## File Purposes

- **`backend/run.py`**: Entry point that calls `create_app()` and starts the Flask development server.
- **`backend/app/__init__.py`**: Contains `create_app()`, which configures Flask, enables CORS, registers error handlers, and registers blueprints.
- **`backend/app/config.py`**: Loads `.env` and defines the `Config` class (`DEBUG`, `PORT`, `CORS_ORIGINS`, `TESTING`).
- **`backend/app/routes/health.py`**: Defines `health_bp` with `GET /api/health` and `POST /api/health/echo`.
- **`backend/app/utils/errors.py`**: Defines `ValidationError` and registers global JSON error handlers (`400`, `404`, `405`, `500`).
- **`backend/app/utils/validators.py`**: Reusable input validation helpers (`require_json`, `validate_non_empty_string`).
- **`backend/tests/test_health.py`**: Pytest suite testing health check, echo validation, and JSON error responses.
