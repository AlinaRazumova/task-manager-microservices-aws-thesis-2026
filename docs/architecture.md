# System architecture

[← Back to project](../README.md)

## Intent and scope

A Task Manager MVP divided into three FastAPI services and a React frontend. The services expose REST APIs, are deployed as separate Docker containers and use PostgreSQL 15 for persistence.

```mermaid
flowchart TB
 subgraph Client[Presentation]
  Web["React + Vite client"]
 end
 subgraph Backend[FastAPI services]
  Auth["Auth Service<br/>8001"]
  Task["Task Service<br/>8002"]
  Note["Notification Service<br/>8003"]
 end
 DB[("PostgreSQL<br/>shared tasks_db")]
 Web -->|register, login, users| Auth
 Web -->|task CRUD, assignment, audit| Task
 Web -->|inbox, mark read| Note
 Task -->|GET /internal/auth/validate| Auth
 Note -->|GET /internal/auth/validate| Auth
 Task -->|POST /internal/notifications| Note
 Auth --> DB
 Task --> DB
 Note --> DB
 style Client fill:#edf7fd,stroke:#508fb9
 style Backend fill:#f2f6fb,stroke:#91aec9
 style DB fill:#e8f7f1,stroke:#259d86
```

## Responsibility boundaries

| Service | Responsibility | Primary endpoints |
|:--|:--|:--|
| Auth | Register, authenticate, issue/validate JWT, users and roles | `/auth/register`, `/auth/login`, `/auth/me`, `/users`, `/internal/auth/validate` |
| Task | CRUD, assignment, status, filtering, task history and audit | `/tasks`, `/tasks/{task_id}`, `/tasks/{task_id}/assign`, `/audit-logs` |
| Notification | Store/list personal notifications and mark read | `/internal/notifications`, `/notifications`, `/notifications/{notification_id}/read` |

## Authorization

The client sends a bearer JWT to protected backend endpoints. Auth Service supplies an internal token validation endpoint used by Task Service and Notification Service. Role authorization is enforced server-side. The MVP supports `user`, `manager`, `admin`.

The first registered account becomes `admin` when the database is fresh. Regular users only see owned or assigned tasks; managers and administrators can coordinate tasks more broadly. Only administrators manage roles. Notifications are personal for each authenticated account.

## Storage trade-off

All three services currently connect to a **single PostgreSQL instance and shared database**. This simplifies local reproducibility and thesis demonstration but increases coupling. It should not be described as fully autonomous database-per-service microservices. Entity IDs are used across service boundaries; production-level schema isolation and migration ownership are out of MVP scope.

## Observability and error handling

Each API offers `/health` and OpenAPI/Swagger. Request logging and structured errors help diagnose issues. Example error shape:

```json
{"code":"VALIDATION_ERROR","message":"Request validation failed","details":[]}
```

## Design limitations

- HTTP on localhost is appropriate for local demonstration, but a real Internet deployment requires HTTPS and appropriate secret management.
- Notification Service handles **in-app notifications**; email sending is not a completed capability.
- Shared PostgreSQL database is one of the explicit MVP compromises.
- AWS deployment was demonstrated during development, but not promised to be continuously running.

See [communication diagram](communication-diagram.md), [data model](database-diagram.md), [AWS deployment](aws-deployment.md).
