# SQLAlchemy ORM Guide

## What is SQL and What is an ORM?
- **SQL (Structured Query Language):** The language databases understand to create tables and read/write rows (`SELECT`, `INSERT`, `UPDATE`, `DELETE`).
- **ORM (Object-Relational Mapper):** A library that lets you work with database tables as normal Python classes (`Task`) and rows as Python objects (`task = Task(title="...")`).
- **Why SQLAlchemy?** It prevents SQL injection by default, works cleanly with Flask (`Flask-SQLAlchemy`), manages connections/sessions, and lets us switch from SQLite to PostgreSQL later with minimal code changes.

## How SQLAlchemy Communicates with SQLite
1. You define Python model classes inheriting from `db.Model` in `app/models/task.py`.
2. In `app/__init__.py`, `db.init_app(app)` connects SQLAlchemy to `SQLALCHEMY_DATABASE_URI` (`sqlite:///tasks.db`).
3. `db.create_all()` inspects your models and executes `CREATE TABLE IF NOT EXISTS ...` in SQLite.
4. When you call `db.session.add(task)` and `db.session.commit()`, SQLAlchemy translates your Python object into a parameterized `INSERT` SQL statement and sends it to SQLite's built-in Python driver (`sqlite3`).

## Equivalent SQL for Common ORM Operations

### 1. Create a Task
**ORM:**
```python
task = Task(title="Learn SQLAlchemy", priority="high")
db.session.add(task)
db.session.commit()
```
**Equivalent SQL:**
```sql
INSERT INTO tasks (title, description, priority, is_completed, created_at, updated_at)
VALUES ('Learn SQLAlchemy', '', 'high', 0, '2026-12-12 ...', '2026-12-12 ...');
```

### 2. Read All Tasks
**ORM:**
```python
tasks = db.session.query(Task).all()
```
**Equivalent SQL:**
```sql
SELECT id, title, description, priority, category, deadline, is_completed, created_at, updated_at
FROM tasks;
```

### 3. Read One Task by ID
**ORM:**
```python
task = db.session.get(Task, 1)
```
**Equivalent SQL:**
```sql
SELECT * FROM tasks WHERE id = 1;
```

### 4. Update a Task
**ORM:**
```python
task.is_completed = True
db.session.commit()
```
**Equivalent SQL:**
```sql
UPDATE tasks SET is_completed = 1, updated_at = '2026-12-12 ...' WHERE id = 1;
```

### 5. Delete a Task (and Cascade Subtasks)
**ORM:**
```python
db.session.delete(task)
db.session.commit()
```
**Equivalent SQL:**
```sql
DELETE FROM subtasks WHERE task_id = 1;
DELETE FROM tasks WHERE id = 1;
```
