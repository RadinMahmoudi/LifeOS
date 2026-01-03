import os
import sys
import time
import subprocess
import urllib.request
import pytest


@pytest.fixture(scope='session')
def dev_server():
    """Start Django dev server in background and return the base URL.

    Uses the current Python interpreter (so it runs in the virtualenv) and
    waits until the server responds before yielding.
    """
    python = sys.executable
    port = os.environ.get('DJANGO_DEV_PORT', '8001')
    base = f'http://127.0.0.1:{port}'

    env = os.environ.copy()
    env['PYTHONUNBUFFERED'] = '1'

    proc = subprocess.Popen([python, 'manage.py', 'runserver', f'127.0.0.1:{port}', '--noreload'], env=env,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Wait for server to be reachable
    for _ in range(60):
        try:
            urllib.request.urlopen(base, timeout=1)
            break
        except Exception:
            time.sleep(0.5)
    else:
        proc.kill()
        raise RuntimeError('Dev server failed to start')

    yield base

    # Teardown
    proc.terminate()
    try:
        proc.wait(timeout=3)
    except Exception:
        proc.kill()


@pytest.fixture(scope='session')
def create_user():
    """Helper to create a user in the running Django project's database using manage.py shell."""
    def _create(username='testuser', password='password'):
        env = os.environ.copy()
        cmd = [sys.executable, 'manage.py', 'shell', '-c', (
            "from django.contrib.auth.models import User; "
            f"User.objects.filter(username=\"{username}\").delete(); "
            f"User.objects.create_user(\"{username}\", \"{username}@example.com\", \"{password}\")"
        )]
        subprocess.run(cmd, env=env, check=True)
    return _create
