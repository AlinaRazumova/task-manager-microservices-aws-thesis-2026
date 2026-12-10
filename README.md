# Task Manager · Cloud Microservices Engineering Thesis

<p align="center">
  <img src="assets/hero.svg" alt="Task Manager — React, FastAPI microservices, PostgreSQL and AWS" width="100%" />
</p>

<p align="center">
  <strong>Engineering thesis project</strong> · FastAPI · React · PostgreSQL · Docker Compose · AWS
</p>

<p align="center">
  <a href="https://github.com/AlinaRazumova/task-manager-microservices-aws-thesis-2026/actions/workflows/tests.yml"><img alt="Automated tests" src="https://github.com/AlinaRazumova/task-manager-microservices-aws-thesis-2026/actions/workflows/tests.yml/badge.svg" /></a>
  <img alt="Python 3.11" src="https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white" />
  <img alt="FastAPI" src="https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white" />
  <img alt="Docker Compose" src="https://img.shields.io/badge/Containers-Docker%20Compose-2496ED?logo=docker&logoColor=white" />
  <img alt="AWS" src="https://img.shields.io/badge/Cloud-AWS-232F3E?logo=amazonaws&logoColor=white" />
</p>

> **Project status:** Working local MVP with automated tests. AWS deployment was implemented and demonstrated during development; cloud resources may be stopped to control costs. The CI badge reflects the *actual* latest GitHub Actions result once the workflow is published.

## At a glance

Task Manager is a browser-based task coordination application built as three Python **FastAPI** backend services and a **React/Vite** client. It demonstrates microservice boundaries, HTTP REST communication, JWT authentication, role-based authorization, persistent storage, event notifications, and an AWS-oriented deployment architecture.

| Area | Implementation |
|:--|:--|
| Identity | Registration, login, JWT access tokens, roles (`user`, `manager`, `admin`) |
| Task management | Create, list, filter, search, update, assign and delete tasks |
| Collaboration | Personal notifications and task history / audit log |
| Backend | FastAPI, Pydantic, SQLAlchemy, PostgreSQL 15 |
| Frontend | React + Vite |
| Deployment | Docker Compose locally; ECR, ECS Fargate, RDS, ALB and CloudWatch explored in AWS |
| Quality assurance | Unit tests, API smoke tests, isolated integration tests, GitHub Actions |

## Architecture

```mermaid
flowchart LR
    C["React / Vite<br/>Browser client"]
    A["Auth Service<br/>:8001"]
    T["Task Service<br/>:8002"]
    N["Notification Service<br/>:8003"]
    D[("PostgreSQL 15<br/>shared development DB")]
    C -->|"REST / JWT"| A
    C -->|"REST / JWT"| T
    C -->|"REST / JWT"| N
    T -->|"token validation"| A
    N -->|"token validation"| A
    T -->|"notification event"| N
    A --> D
    T --> D
    N --> D
    classDef service fill:#173454,stroke:#4aa6ce,color:#f4fbff;
    class A,T,N service;
    classDef data fill:#204b48,stroke:#4eb6a1,color:#f4fbff;
    class D data;
```

**Important design note:** the three services are independently containerized, but currently **share one PostgreSQL database**. This is a deliberate MVP simplification and is not the database-per-service pattern.

Read the detailed [architecture](docs/architecture.md), [request sequence](docs/communication-diagram.md) and [database diagram](docs/database-diagram.md).

## Features and access control

| Capability | User | Manager | Admin |
|:--|:--:|:--:|:--:|
| Personal/assigned tasks | ✓ | ✓ | ✓ |
| Global task overview | — | ✓ | ✓ |
| Task assignment | — | ✓ | ✓ |
| Personal notifications | ✓ | ✓ | ✓ |
| Global audit log | — | ✓ | ✓ |
| Manage user roles | — | — | ✓ |

*Exact permissions are enforced server-side and are described in [architecture](docs/architecture.md).*

## Quick start

**Requirements:** Docker Desktop and Docker Compose. Commands below run from the project root.

1. Copy `.env.example` to `.env`, then set a **unique** `POSTGRES_PASSWORD` and strong `JWT_SECRET_KEY` in `.env`. Never commit `.env`.
2. Start the stack:

```powershell
docker compose up -d --build
docker compose ps
```

3. Open the application and API documentation:

| Component | Local URL |
|:--|:--|
| Web client | http://localhost:3000 |
| Auth Swagger | http://localhost:8001/docs |
| Task Swagger | http://localhost:8002/docs |
| Notification Swagger | http://localhost:8003/docs |

4. Stop safely, **preserving database data**:

```powershell
docker compose down
```

Do **not** use `docker compose down -v` on the working environment unless intentionally deleting the database volume.

## Testing

Locally verified during final preparation:

| Suite | Observed result |
|:--|:--|
| Task schema unit tests | **12 passed** |
| API smoke checks | **6 PASS** |
| Integration tests | **3 passed** (isolated test stack) |

These are historical local results, not a claim that the current GitHub runner has already passed. For reproducible local testing and safety notes, see [Testing guide](docs/testing.md). CI automatically creates an isolated, temporary test stack; it does not depend on a locally running database.

## AWS engineering work

AWS prototype deployed using **Amazon ECR** (images), **ECS Fargate** (containers), **Amazon RDS for PostgreSQL** (database), **Application Load Balancer** (HTTP routing), and **CloudWatch Logs** (observability), in `eu-central-1`. Resources were stopped or removed after testing to reduce charges. See [AWS deployment overview](docs/aws-deployment.md) for what was built, operational trade-offs and reproduction considerations.

## Documentation

| Document | What it explains |
|:--|:--|
| [Architecture](docs/architecture.md) | Components, data flow, authorization, boundaries |
| [Service communication](docs/communication-diagram.md) | End-to-end login/task/notification sequence |
| [Database design](docs/database-diagram.md) | Entity relationships and schema caveats |
| [AWS deployment](docs/aws-deployment.md) | Deployment architecture and cost considerations |
| [Testing](docs/testing.md) | Unit, smoke, integration and CI |
| [API reference](docs/api-reference.md) | Actual documented endpoint inventory |
| [Demo walkthrough](docs/demo.md) | Suggested engineering-thesis demonstration |
| [Projekt — podsumowanie PL](docs/podsumowanie-pl.md) | Short Polish summary for thesis presentation |
| [Development notes](docs/release-notes.md) | Changes and known limitations |

## Repository structure

```text
.
├── auth-service/                  # Authentication + users
├── task-service/                  # Task lifecycle + audit
├── notification-service/          # User notifications
├── frontend/                      # React application
├── tests/                         # API smoke and integration tests
├── tools/                         # CI smoke checks and publication helpers
├── docs/                          # Architecture / AWS / demo documentation
├── assets/                        # README visual
├── .github/workflows/tests.yml    # Automated tests
├── docker-compose.yml             # Local application
├── docker-compose.test.yml        # Isolated API test stack
└── .env.example                    # Safe environment-variable template
```

## Scope and limitations

This is an **engineering-thesis MVP**, not a production SaaS. It uses a shared development database, local HTTP, a demonstration-oriented React frontend and in-app notifications (not actual email delivery). Production hardening, database-per-service separation, secret management, TLS and fully automated cloud deployment are possible future improvements. The thesis and repository should describe these distinctions precisely.

## Credits and provenance

Developed as an engineering thesis project by **Alina Razumova**. Project history includes collaborative development; Git commit authorship and credit for earlier contributions are preserved. Some diagrams and documentation originated in the earlier [development repository](https://github.com/AlinaRazumova/microservices-backend-project) and were refined for the thesis presentation.
