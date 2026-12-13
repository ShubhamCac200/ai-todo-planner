# Debugging Guide

Common issues and how to solve them:

### 1. `ModuleNotFoundError: No module named 'flask'`
- **Cause:** You are running `python` outside your virtual environment (`venv`).
- **Fix:** Activate the virtual environment first:
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
  Or run Python directly from `.\venv\Scripts\python.exe`.

### 2. `400 Bad Request: Request Content-Type must be application/json.`
- **Cause:** You sent a `POST` request in Postman without selecting **raw -> JSON** (so Postman sent `text/plain`).
- **Fix:** In Postman, set **Body -> raw** and change the dropdown from `Text` to `JSON`.

### 3. `405 Method Not Allowed`
- **Cause:** You sent the wrong HTTP method (for example, `POST` to `/api/health` which only accepts `GET`).
- **Fix:** Check the method in `docs/API_DOCUMENTATION.md`.

### 4. `AttributeError: module 'app' has no attribute 'errorhandler'`
- **Cause:** Writing `import app.models` inside `create_app()` rebinds the local variable `app` (which held the `Flask` instance) to the `app` Python package module!
- **Fix:** Use `from app import models` instead of `import app.models` so the local `app` variable is not overwritten.
