# Testing and quality assurance

[← Back to project](../README.md)

## Evidence from local preparation

| Level | Execution | Observed result |
|:--|:--|:--|
| Unit | Task schema validation (`task-service/tests`) | 12 passed |
| Smoke | Three `/health` endpoints + unauthorized access | 6 passed |
| Integration | Health, protected endpoints, register/login/task lifecycle | 3 passed |

These results were observed on the developer's local Windows environment. A new clone should run tests again; a CI green check is not guaranteed until the GitHub workflow completes.

## Standard application startup (working data preserved)

```powershell
docker compose up -d --build
docker compose ps
```

Stop safely:

```powershell
docker compose down
```

**Never use `down -v` against working data** unless deliberately destroying the PostgreSQL volume.

## Isolated integration environment

The separate `docker-compose.test.yml` defines its own PostgreSQL container and volume, with ports 5433 / 18001 / 18002 / 18003. Do not combine the two Compose files using `-f` multiple times: the test file is intended to be **standalone**.

Set ephemeral secrets in PowerShell:

```powershell
$env:TEST_DB_PASSWORD = (py -c "import secrets; print(secrets.token_hex(16))")
$env:TEST_JWT_SECRET_KEY = (py -c "import secrets; print(secrets.token_hex(32))")
```

For an already-initialized test database volume, reuse its original database password; PostgreSQL initialization variables do not change passwords after initialization.

Launch and check:

```powershell
docker compose -f docker-compose.test.yml -p taskmanager_test up -d --build
docker compose -f docker-compose.test.yml -p taskmanager_test ps
```

Execute the tests with isolated URLs, setting write permission **only after confirming the isolated stack**:

```powershell
$env:TM_AUTH_URL = 'http://127.0.0.1:18001'
$env:TM_TASK_URL = 'http://127.0.0.1:18002'
$env:TM_NOTIFICATION_URL = 'http://127.0.0.1:18003'
$env:TM_TEST_ISOLATED = 'YES'
py -m pytest -v tests/test_integration.py
Remove-Item Env:TM_TEST_ISOLATED
```

The successful lifecycle test uses a newly generated account email on `example.com` (not `example.test`, which the application's email validator rejects). It can create an account in the **test** database; this is expected.

Unit tests inside Task Service:

```powershell
docker compose run --rm --no-deps task-service sh -c 'pip install -r requirements-test.txt && python -m pytest -q tests'
```

Stop isolated test containers without deleting the data:

```powershell
docker compose -f docker-compose.test.yml -p taskmanager_test down
```

## GitHub Actions CI

`.github/workflows/tests.yml` generates fresh secrets in an ephemeral GitHub-hosted runner, builds only the **test** stack, waits for all three backend health endpoints, runs Task Service schema tests and runs the integration suite with `TM_TEST_ISOLATED=YES`. It prints container logs if a job fails and removes the **disposable CI** volume at the end. No GitHub secrets are required for these local container tests.

GitHub Actions is a **CI test workflow**, not an automatic AWS deployment.

## Known warnings

An `anyio` plugin deprecation warning observed under pytest 9 does not mark a test failure. The project's custom `write_test` pytest marker is registered in `pytest.ini`.
