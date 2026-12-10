"""Opt-in integration tests. Run ONLY against a disposable isolated test stack.

PowerShell:
  $env:TM_TEST_ISOLATED = 'YES'
  py -m pytest -v tests/test_integration.py
  Remove-Item Env:TM_TEST_ISOLATED

Requirements: pytest, services on 8001/8002/8003, isolated test databases.
"""

import json
import os
import uuid
from urllib import error, request

import pytest

AUTH = os.getenv('TM_AUTH_URL', 'http://localhost:8001').rstrip('/')
TASKS = os.getenv('TM_TASK_URL', 'http://localhost:8002').rstrip('/')
NOTIFICATIONS = os.getenv('TM_NOTIFICATION_URL', 'http://localhost:8003').rstrip('/')


def api(method, url, payload=None, token=None):
    body = json.dumps(payload).encode('utf-8') if payload is not None else None
    headers = {'Content-Type': 'application/json'}
    if token:
        headers['Authorization'] = f'Bearer {token}'
    req = request.Request(url, data=body, headers=headers, method=method)
    try:
        with request.urlopen(req, timeout=10) as res:
            raw = res.read()
            return res.status, json.loads(raw) if raw else None
    except error.HTTPError as ex:
        raw = ex.read()
        try:
            parsed = json.loads(raw)
        except (ValueError, UnicodeDecodeError):
            parsed = raw.decode('utf-8', 'replace')
        return ex.code, parsed


def test_health_endpoints():
    for service in (AUTH, TASKS, NOTIFICATIONS):
        code, _ = api('GET', f'{service}/health')
        assert code == 200, f'{service}/health returned {code}'


def test_protected_endpoints_without_token():
    # 401 and 403 are both valid denials, depending on middleware.
    for url in (f'{AUTH}/auth/me', f'{TASKS}/tasks', f'{NOTIFICATIONS}/notifications'):
        code, _ = api('GET', url)
        assert code in (401, 403), f'{url} unexpectedly returned {code}'


@pytest.mark.write_test
def test_register_login_and_task_lifecycle():
    if os.getenv('TM_TEST_ISOLATED') != 'YES':
        pytest.skip('Write test disabled: use ONLY isolated disposable test database and set TM_TEST_ISOLATED=YES')

    identifier = uuid.uuid4().hex[:12]
    email = f'integration_{identifier}@example.com'
    password = 'Test-Only-Password-4681!'
    username = f'auto_{identifier}'
    status, registered = api('POST', f'{AUTH}/auth/register', {
        'email': email, 'username': username, 'password': password
    })
    assert status in (200, 201), f'Registration failed ({status}): {registered}'

    status, logged_in = api('POST', f'{AUTH}/auth/login', {
        'email': email, 'password': password
    })
    assert status == 200 and isinstance(logged_in, dict), f'Login failed ({status}): {logged_in}'
    token = logged_in.get('access_token')
    assert token, f'Login response missing access_token; got keys {list(logged_in)}'

    status, current = api('GET', f'{AUTH}/auth/me', token=token)
    assert status == 200, f'/auth/me failed ({status}): {current}'

    status, created = api('POST', f'{TASKS}/tasks', {
        'title': f'Automated test task {identifier}',
        'description': 'Temporary task created in isolated test DB',
        'status': 'todo', 'priority': 'medium'
    }, token=token)
    if status in (401, 403):
        pytest.skip('Newly registered user has no permission to create tasks. Task workflow requires manager/admin token in isolated stack.')
    assert status in (200, 201) and isinstance(created, dict), f'Create task failed ({status}): {created}'
    task_id = created.get('id')
    assert isinstance(task_id, int), f'Created task did not return integer id: {created}'

    try:
        status, fetched = api('GET', f'{TASKS}/tasks/{task_id}', token=token)
        assert status == 200 and fetched.get('id') == task_id, f'Fetch failed ({status}): {fetched}'

        status, updated = api('PUT', f'{TASKS}/tasks/{task_id}', {'status': 'in_progress'}, token=token)
        assert status in (200, 204), f'Update failed ({status}): {updated}'

        status, history = api('GET', f'{TASKS}/tasks/{task_id}/history', token=token)
        assert status == 200, f'History failed ({status}): {history}'
    finally:
        code, result = api('DELETE', f'{TASKS}/tasks/{task_id}', token=token)
        assert code in (200, 204), f'Cleanup failed ({code}): {result}'
