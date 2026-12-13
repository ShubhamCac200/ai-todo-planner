# API Documentation

Base URL: `http://localhost:5000`

---

## Health & Practice Endpoints (Phase 2)

### 1. Health Check
- **Method & URL:** `GET /api/health`
- **Purpose:** Verify the Flask server is running and reachable.
- **Response (`200 OK`):**
```json
{
  "status": "ok",
  "message": "AI Todo & Daily Planner API is running"
}
```

### 2. Echo (Validation Practice)
- **Method & URL:** `POST /api/health/echo`
- **Purpose:** Demonstrates JSON request parsing and input validation.
- **Request Body (`application/json`):**
```json
{
  "message": "Hello Flask"
}
```
- **Success Response (`200 OK`):**
```json
{
  "received": "Hello Flask",
  "length": 11
}
```
- **Error Response (`400 Bad Request`):**
```json
{
  "error": "Validation Error",
  "message": "'message' is required."
}
```

---

## Task CRUD Endpoints (Phase 4)

### 1. Create a Task
- **Method & URL:** `POST /api/tasks`
- **Purpose:** Validate and create a new task in SQLite.
- **Request Body (`application/json`):**
```json
{
  "title": "Finish Flask CRUD",
  "description": "Build and test POST /api/tasks",
  "priority": "high",
  "category": "Study",
  "deadline": "2026-12-20T18:00:00"
}
```
  *(Only `title` is required; `priority` defaults to `"medium"`.)*
- **Success Response (`201 Created`):**
```json
{
  "task": {
    "id": 1,
    "title": "Finish Flask CRUD",
    "description": "Build and test POST /api/tasks",
    "priority": "high",
    "category": "Study",
    "deadline": "2026-12-20T18:00:00",
    "is_completed": false,
    "created_at": "2026-12-13T08:00:00+00:00",
    "updated_at": "2026-12-13T08:00:00+00:00",
    "subtasks": []
  }
}
```
- **Error Response (`400 Bad Request`):** Returned when `title` is missing/blank, `priority` is not `low`/`medium`/`high`, or `deadline` is not valid ISO-8601.

### 2. List All Tasks
- **Method & URL:** `GET /api/tasks`
- **Optional Query Parameters:**
  - `priority` (`low`, `medium`, or `high`)
  - `completed` (`true` or `false`)
  - `category` (exact category name, e.g., `Study`)
- **Example:** `GET /api/tasks?priority=high&completed=false`
- **Success Response (`200 OK`):**
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Finish Flask CRUD",
      "priority": "high",
      "is_completed": false
    }
  ],
  "count": 1
}
```

### 3. Get a Single Task
- **Method & URL:** `GET /api/tasks/<id>`
- **Success Response (`200 OK`):** `{"task": {...}}`
- **Error Response (`404 Not Found`):** `{"error": "Not Found", "message": "Task with id 99 was not found."}`

### 4. Update a Task
- **Method & URL:** `PUT /api/tasks/<id>`
- **Request Body (`application/json`):** Any subset of `title`, `description`, `priority`, `category`, `deadline`, `is_completed`.
- **Success Response (`200 OK`):** `{"task": {...}}`
- **Error Responses:** `400 Bad Request` (invalid field) or `404 Not Found`.

### 5. Delete a Task
- **Method & URL:** `DELETE /api/tasks/<id>`
- **Success Response (`200 OK`):** `{"message": "Task 1 deleted successfully."}`
- **Error Response (`404 Not Found`):** If task does not exist.

### 6. Toggle Task Completion
- **Method & URL:** `PATCH /api/tasks/<id>/complete`
- **Purpose:** Flips `is_completed` (`false -> true` or `true -> false`) without needing a request body.
- **Success Response (`200 OK`):** `{"task": {...}}`
- **Error Response (`404 Not Found`):** If task does not exist.

---

## Standard Error Format
All errors return JSON with `error` and `message` keys:
- `400 Bad Request` / `Validation Error`
- `404 Not Found`
- `405 Method Not Allowed`
- `500 Internal Server Error`
