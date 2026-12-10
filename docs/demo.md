# Thesis demo — suggested walkthrough

[← Back to project](../README.md)

## Before the session

- Start Docker Desktop and run `docker compose up -d --build`.
- Check `docker compose ps`; PostgreSQL should be healthy.
- Open `http://localhost:3000` and the three Swagger pages.
- Use existing demo accounts only if the database has been initialized already. The first account on a fresh database is an admin.
- Do not display `.env`, JWT secrets, real passwords or AWS credentials on screen.

## Five-minute demonstration

| Minute | Demo action | Engineering point |
|:--|:--|:--|
| 0–1 | Explain React + 3 FastAPI services + PostgreSQL | System boundaries |
| 1–2 | Sign in and show user roles | JWT and RBAC |
| 2–3 | Create a task and assign it to another user | Task Service + users integration |
| 3–4 | Change status, show history/audit and notifications | Service communication and persistent events |
| 4–5 | Show `/docs`, test results and AWS architecture | Verification and deployment |

## Short explanation in Polish

> Celem pracy było zaprojektowanie i zaimplementowanie aplikacji Task Manager w architekturze mikroserwisowej. Backend składa się z trzech usług FastAPI: uwierzytelniania, zarządzania zadaniami oraz powiadomień. Frontend powstał w React. Dane są przechowywane w PostgreSQL, a środowisko lokalne uruchamiam za pomocą Docker Compose. Zaimplementowałam autoryzację JWT, role użytkowników, historię zmian i testy automatyczne. Przygotowałam również wdrożenie demonstracyjne w usługach AWS.

## Backup plan

If the live demo fails, explain the architecture with Mermaid diagrams, show the prior local pytest output and the GitHub Actions run status. Do not claim that a failing demonstration succeeded; explain the specific limitation and the observed local evidence.
