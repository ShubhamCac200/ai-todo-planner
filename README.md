# AI Todo & Daily Planner

A learning-first, full-stack AI-powered Todo and Daily Planner built with **Next.js (TypeScript + Tailwind CSS)**, **Python (Flask + SQLAlchemy)**, **SQLite**, and an **OpenAI-compatible LLM API**.

## Current Progress
- [x] **Phase 1:** Project Architecture & Planning
- [x] **Phase 2:** Flask Backend Fundamentals (App Factory, Routes, Validation, Error Handling, Health Check)
- [x] **Phase 3:** Database & SQLAlchemy ORM (`Task` & `Subtask` models with SQLite)
- [x] **Phase 4:** Task CRUD API Endpoints (`POST`, `GET`, `PUT`, `DELETE`, `PATCH`)
- [x] **Phase 5:** Next.js Frontend (TypeScript + Tailwind CSS Dashboard)
- [x] **Phase 6:** AI Integration (Priority, Categorize, Subtask Breakdown, Daily Schedule)

## Backend Setup (Phase 2)

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python run.py
```

The backend runs at `http://localhost:5000`. Verify it with:
- `GET http://localhost:5000/api/health`

## Running Tests

```powershell
cd backend
.\venv\Scripts\pytest.exe -v
```

## Documentation
See the `docs/` folder for detailed guides updated at each phase of development.
