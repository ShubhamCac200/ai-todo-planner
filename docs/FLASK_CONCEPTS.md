# Flask Concepts Guide

## 1. Application Factory (`create_app`)
In `app/__init__.py`, `create_app(test_config=None)` builds and returns a configured `Flask` instance.
- **Why?** It allows us to pass different settings for development vs. automated testing (`TESTING=True`) without changing any code.

## 2. Blueprints
A **Blueprint** is a way to organize related routes into a modular file.
```python
health_bp = Blueprint("health", __name__, url_prefix="/api")
```
Setting `url_prefix="/api"` means `@health_bp.route("/health")` automatically becomes `/api/health`.

## 3. HTTP Methods
- **`GET`**: Read or retrieve data (no request body). Example: `GET /api/health`.
- **`POST`**: Send data to the server (usually in a JSON body). Example: `POST /api/health/echo`.
- If a client sends the wrong method (e.g., `DELETE /api/health`), Flask automatically triggers a `405 Method Not Allowed` error.

## 4. Request & Response Cycle
1. Client sends an HTTP request to Flask.
2. Flask matches the URL and HTTP method to a view function.
3. The view function reads `request` (e.g., `request.get_json()`), validates input, and returns `(jsonify({...}), status_code)`.
4. `jsonify()` converts a Python `dict` into a JSON string and sets the `Content-Type: application/json` response header.

## 5. CORS (Cross-Origin Resource Sharing)
Browsers block JavaScript on `http://localhost:3000` (Next.js) from calling `http://localhost:5000` (Flask) unless the backend explicitly allows it. `Flask-CORS` adds the required `Access-Control-Allow-Origin` headers to `/api/*` responses.

## 6. Custom Error Handling
Using `@app.errorhandler(...)` in `app/utils/errors.py` ensures that even unexpected 404s or validation errors return consistent JSON instead of HTML error pages.
