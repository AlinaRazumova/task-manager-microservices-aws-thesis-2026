# REST API reference

[← Back to project](../README.md)

Generated OpenAPI definitions are available at `/openapi.json`; interactive Swagger documentation is available at `/docs` for each service. The following list is grounded in the endpoint inventory observed during local tests.

## Auth Service — localhost:8001

| Method | Route | Meaning |
|:--|:--|:--|
| POST | `/auth/register` | Register user |
| POST | `/auth/login` | Receive access token |
| GET | `/auth/me` | Current authenticated user |
| GET | `/users` | Users list (authorized roles) |
| GET | `/users/{user_id}` | User details |
| PUT | `/users/{user_id}/role` | Admin role management |
| GET | `/internal/auth/validate` | Internal JWT validation |
| GET | `/health` | Health endpoint |

## Task Service — localhost:8002

| Method | Route | Meaning |
|:--|:--|:--|
| GET, POST | `/tasks` | List / create tasks |
| GET, PUT, DELETE | `/tasks/{task_id}` | Task details / update / delete |
| PUT | `/tasks/{task_id}/assign` | Assign task |
| GET | `/tasks/{task_id}/history` | History for one task |
| GET | `/audit-logs` | Authorized global audit list |
| GET | `/health` | Health endpoint |

Task creation accepts `title` (required), plus optional `description`, `status`, `priority`, `deadline` and `assigned_to`. Title validation requires a nonblank value with a maximum length of 255 characters.

## Notification Service — localhost:8003

| Method | Route | Meaning |
|:--|:--|:--|
| POST | `/internal/notifications` | Internal notification creation |
| GET | `/notifications` | Personal inbox |
| PUT | `/notifications/{notification_id}/read` | Mark notification read |
| GET | `/health` | Health endpoint |

## HTTP conventions

- Protected endpoints require `Authorization: Bearer <JWT>`.
- Requests and responses use JSON for the main API.
- Validation errors can return HTTP 422 and include a structured `code`, `message` and `details` response.
- The service's OpenAPI schema is the source of truth for exact request and response models.
