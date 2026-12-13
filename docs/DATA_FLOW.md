# Data Flow

## Example Flow: `POST /api/tasks` (Creating a Task)

```mermaid
sequenceDiagram
    participant Client as Client (Postman / Next.js)
    participant Flask as Flask Route (tasks.py)
    participant Val as Validators (validators.py)
    participant ORM as SQLAlchemy (db.session)
    participant DB as SQLite (tasks.db)

    Client->>Flask: POST /api/tasks + JSON body
    Flask->>Val: require_json() & validate fields
    alt Invalid input
        Val-->>Flask: raise ValidationError
        Flask-->>Client: 400 Bad Request (JSON error)
    else Valid input
        Val-->>Flask: cleaned values
        Flask->>ORM: Task(...) -> db.session.add() -> commit()
        ORM->>DB: INSERT INTO tasks (...)
        DB-->>ORM: New row id=1
        ORM-->>Flask: Task object with id=1
        Flask-->>Client: 201 Created + {"task": {...}}
    end
```
