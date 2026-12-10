# Release notes and current scope

[← Back to project](../README.md)

## Demonstrated functionality

- Authentication, registration, JWT and `user` / `manager` / `admin` roles.
- CRUD operations on tasks, assignment, filters, search, status and priority.
- In-app notifications, task history and audit log.
- React client, FastAPI OpenAPI pages and Docker Compose environment.
- Basic data validation including nonblank, maximum-length task titles.
- Local automated unit, API and integration testing.
- AWS deployment prototype with ECR, Fargate, RDS, ALB and CloudWatch.

## Final packaging improvements

- Consolidated GitHub-facing README and Mermaid documentation.
- Reproducible GitHub Actions integration/unit tests using an isolated test database.
- Safer stop instructions preserving local PostgreSQL data.
- Clear separation between local working MVP, historical AWS demonstration and CI workflow.

## Known limitations

- Shared PostgreSQL DB instead of per-service databases.
- In-app notifications; no actual outbound email provider.
- CI tests; no production-grade automatic AWS release pipeline.
- No promise of a continuously online hosted environment.

## Attribution

This repository is prepared as the final thesis presentation from an earlier collaborative development history. Existing Git commits must preserve original authorship.
