"""Non-destructive checks of a locally running Docker Compose deployment."""
import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

services = {
    "Auth Service": 8001,
    "Task Service": 8002,
    "Notification Service": 8003,
}
failures = []
for name, port in services.items():
    url = f"http://localhost:{port}/health"
    try:
        with urlopen(url, timeout=5) as response:
            data = json.load(response)
            ok = response.status == 200 and data.get("status") == "healthy"
        print(f"{'PASS' if ok else 'FAIL'} {name}: {url}")
        if not ok:
            failures.append(name)
    except (URLError, ValueError, TimeoutError) as exc:
        print(f"FAIL {name}: {exc}")
        failures.append(name)

# Authenticated endpoints must reject requests without a token.
for name, port, path in [
    ("Auth Service", 8001, "/auth/me"),
    ("Task Service", 8002, "/tasks"),
    ("Notification Service", 8003, "/notifications"),
]:
    url = f"http://localhost:{port}{path}"
    try:
        with urlopen(Request(url), timeout=5) as response:
            status = response.status
    except HTTPError as exc:
        status = exc.code
    except (URLError, TimeoutError) as exc:
        print(f"FAIL protected {name}: {exc}")
        failures.append(name + " auth")
        continue
    ok = status in (401, 403)
    print(f"{'PASS' if ok else 'FAIL'} protected {name}: HTTP {status}")
    if not ok:
        failures.append(name + " auth")

raise SystemExit(1 if failures else 0)
