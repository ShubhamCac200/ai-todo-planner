# System Architecture

## Overview

The AI Todo & Daily Planner uses a **client-server architecture** where the Next.js frontend and Flask backend communicate over HTTP using JSON.

```mermaid
flowchart LR
    User["User (Browser)"] --> Frontend["Next.js Frontend\n(localhost:3000)"]
    Frontend -- "HTTP + JSON (CORS)" --> Backend["Flask API Backend\n(localhost:5000)"]
    Backend -- "SQLAlchemy ORM (Phase 3+)" --> DB[("SQLite Database\ntasks.db")]
    Backend -- "HTTPS + API Key (Phase 6)" --> LLM["OpenAI-Compatible LLM API"]
```

## Key Architectural Decisions

1. **Application Factory Pattern (`create_app`)**: Instead of creating a global `app = Flask(__name__)` at import time, we wrap app creation in `create_app()`. This makes testing easy because Pytest can spin up an isolated app with `TESTING=True`.
2. **Blueprints (`health_bp`)**: Routes are grouped by feature into Flask Blueprints rather than dumped into one file.
3. **Centralized JSON Error Handling**: Flask's default error pages return HTML. We register custom error handlers in `app/utils/errors.py` so every error (`400`, `404`, `405`, `500`) returns structured JSON.
4. **Environment Variables via `.env`**: Configuration and secrets are never hardcoded; `app/config.py` reads them from `.env` using `python-dotenv`.
