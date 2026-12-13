# Database Design

## Core Database Concepts

- **Database:** An organized, persistent collection of structured data stored on disk (for us, a single SQLite file `instance/tasks.db`).
- **Table:** A collection of related records, similar to a spreadsheet tab (`tasks`, `subtasks`).
- **Columns:** The defined fields/attributes of a table (e.g., `title`, `priority`, `is_completed`).
- **Rows:** Individual records in a table (each row in `tasks` is one specific todo item).
- **Primary Key (`PK`):** A column (`id`) that uniquely identifies every row in a table. No two rows can have the same primary key.
- **Foreign Key (`FK`):** A column (`subtasks.task_id`) that references the Primary Key (`tasks.id`) of another table, creating a link between them.

## Schema Diagram (Entity-Relationship)

```mermaid
erDiagram
    TASKS ||--o{ SUBTASKS : "has many"
    TASKS {
        int id PK
        string title
        text description
        string priority
        string category
        datetime deadline
        boolean is_completed
        datetime created_at
        datetime updated_at
    }
    SUBTASKS {
        int id PK
        int task_id FK
        string title
        boolean is_completed
    }
```

## Table Details

### `tasks`
| Column | Type | Constraints | Purpose |
| :--- | :--- | :--- | :--- |
| `id` | `Integer` | Primary Key | Unique task identifier |
| `title` | `String(200)` | Not Null | Short task name |
| `description` | `Text` | Nullable | Optional detailed notes |
| `priority` | `String(20)` | Not Null, default `"medium"` | `"low"`, `"medium"`, or `"high"` |
| `category` | `String(50)` | Nullable | Optional label (e.g., `"Work"`) |
| `deadline` | `DateTime` | Nullable | Optional due date/time |
| `is_completed` | `Boolean` | Not Null, default `False` | Completion status |
| `created_at` | `DateTime` | Not Null | UTC timestamp when created |
| `updated_at` | `DateTime` | Not Null | UTC timestamp when last modified |

### `subtasks`
| Column | Type | Constraints | Purpose |
| :--- | :--- | :--- | :--- |
| `id` | `Integer` | Primary Key | Unique subtask identifier |
| `task_id` | `Integer` | Foreign Key -> `tasks.id`, Not Null | Links subtask to parent task |
| `title` | `String(200)` | Not Null | Step description |
| `is_completed` | `Boolean` | Not Null, default `False` | Subtask completion status |
