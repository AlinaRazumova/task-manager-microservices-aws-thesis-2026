# Service communication

[← Back to project](../README.md)

## Login and task lifecycle

```mermaid
sequenceDiagram
    autonumber
    actor U as User
    participant C as React client
    participant A as Auth Service
    participant T as Task Service
    participant N as Notification Service
    participant D as PostgreSQL
    U->>C: Enter credentials
    C->>A: POST /auth/login
    A->>D: Lookup user / verify password
    D-->>A: User record
    A-->>C: Access token (JWT)
    U->>C: Create task
    C->>T: POST /tasks + Bearer JWT
    T->>A: GET /internal/auth/validate
    A-->>T: Identity and role
    T->>D: Insert task + audit event
    D-->>T: Task identifier
    opt Notification event
      T->>N: POST /internal/notifications
      N->>D: Persist notification
    end
    T-->>C: Created task
    U->>C: View notifications
    C->>N: GET /notifications + Bearer JWT
    N->>A: GET /internal/auth/validate
    A-->>N: Authenticated user
    N->>D: Query personal notifications
    D-->>N: Notifications
    N-->>C: Notification list
```

The diagram illustrates the intended application flow, not a guaranteed synchronous event for every change. It follows the route inventory visible in FastAPI OpenAPI and the original architecture documentation.

## HTTP boundary table

| Caller | Callee | Purpose |
|:--|:--|:--|
| Browser | Auth | Sign in, registration, user view |
| Browser | Task | Tasks, assignments, history and audit |
| Browser | Notification | Personal notification inbox |
| Task | Auth | Validate JWT |
| Notification | Auth | Validate JWT |
| Task | Notification | Create notification event |

The backend services use SQLAlchemy to connect to the common database during local deployment.
