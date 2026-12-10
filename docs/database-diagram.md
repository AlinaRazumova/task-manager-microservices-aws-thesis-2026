# Data model — PostgreSQL

[← Back to project](../README.md)

```mermaid
erDiagram
    USERS {
        integer id PK
        string email UK
        string username UK
        string hashed_password
        string role
        datetime created_at
    }
    TASKS {
        integer id PK
        string title
        text description
        string status
        string priority
        datetime deadline
        integer owner_id
        integer assigned_to
        datetime created_at
        datetime updated_at
    }
    NOTIFICATIONS {
        integer id PK
        integer user_id
        integer task_id
        string title
        text message
        boolean is_read
        datetime created_at
    }
    AUDIT_LOGS {
        integer id PK
        integer task_id
        integer actor_id
        string action
        text details
        datetime created_at
    }
    USERS ||--o{ TASKS : "owns / is assigned"
    USERS ||--o{ NOTIFICATIONS : "receives"
    TASKS ||--o{ NOTIFICATIONS : "may trigger"
    TASKS ||--o{ AUDIT_LOGS : "has events"
    USERS ||--o{ AUDIT_LOGS : "acts"
```

## Interpretation

This is a **logical conceptual diagram** based on the development repository's data model and its audit-log update. The lines show application-level relationships through IDs, **not a promise that SQL foreign-key constraints exist for every line**. Check exact SQLAlchemy model definitions before treating it as a physical database schema.

Task changes are recorded in an `audit_logs` table and exposed through `/audit-logs` and `/tasks/{task_id}/history`. The shared database is an MVP trade-off, not database-per-service isolation.
