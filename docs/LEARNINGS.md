# Learnings Log

## Phase 1: Project Architecture
- Learned the difference between a **stateless** app (Email Rewriter) and a **stateful** app (Todo Planner with SQLite).
- Designed a clean separation of concerns: `config`, `models`, `routes`, `services`, and `utils`.
- Established the AI safety rule: **AI suggests -> User approves -> Backend validates -> Database saves**.

## Phase 2: Flask Backend Fundamentals
- Used the **Application Factory** pattern (`create_app`) so testing and development configs stay isolated.
- Organized routes using **Blueprints** (`health_bp`) with `/api` prefix.
- Built reusable JSON validation (`require_json`, `validate_non_empty_string`) and custom `ValidationError` handling so all errors return consistent JSON.
- Verified behavior with 6 automated Pytest tests using `app.test_client()`.

## Phase 3: Database and SQLAlchemy
- Learned relational database concepts: tables, rows, columns, primary keys, foreign keys, SQL, and ORMs.
- Separated `db = SQLAlchemy()` into `app/extensions.py` to avoid circular imports.
- Built `Task` and `Subtask` models with a one-to-many relationship and `cascade="all, delete-orphan"`.
- Discovered a subtle Python gotcha: `import app.models` inside `create_app()` shadows the local `app` Flask instance variable (`from app import models` avoids this).

## Phase 4: CRUD API Development (In Progress)
- Built `POST /api/tasks` with `201 Created` status code and strict input validation (`title`, `priority`, `deadline`).
- Built `GET /api/tasks` using `request.args` for optional query filtering (`priority`, `completed`, `category`) and `.order_by()` for newest-first sorting.
- Completed Phase 4 CRUD endpoints (`GET /<id>`, `PUT /<id>`, `DELETE /<id>`, `PATCH /<id>/complete`) using a shared `_get_task_or_404()` helper and `NotFoundError`.
- Added explicit typed `__init__` on `Task` and `Subtask` so static type checkers (Pylance) provide autocomplete instead of false-positive warnings.

## Phase 5: Next.js Frontend
- Built a modular React + TypeScript + Tailwind CSS UI (`TaskForm`, `TaskList`, `TaskItem`, `HomePage`).
- Centralized all `fetch` calls in `src/lib/api.ts` with typed responses and unified error parsing.
- Learned how `useState`, `useEffect`, props, loading states, and error banners work together with Flask-CORS.

## Phase 6: AI Integration
- Integrated an OpenAI-compatible LLM API in `app/services/ai_service.py` using `system` + `user` messages and `response_format={"type": "json_object"}`.
- Enforced strict backend validation of AI output and `AIServiceError` handling (`502`/`503`).
- Preserved human-in-the-loop safety: AI only suggests; the user must click **Approve** before anything is saved to SQLite.
