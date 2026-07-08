"""Shared fixtures for browser-driven end-to-end tests.

Each E2E spec gets its own isolated Flask server + temporary SQLite database.
This keeps tests fully independent and avoids state leaking between specs, which
is what "a more persistent DB" means in practice: a stable DB per test run.

Tests point the pytest-playwright ``page`` fixture at the local server via full
URLs.  You can also point E2E tests at an already-running server:

    GENESIS_BASE_URL=http://127.0.0.1:5000 pytest e2e/
"""
import os
import shutil
import socket
import subprocess
import sys
import time

import pytest


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def _free_port():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    sock.close()
    return port


def _wait_for_server(url, timeout=30):
    import urllib.request
    deadline = time.time() + timeout
    last_exc = None
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=1):
                return
        except Exception as exc:  # noqa: BLE001
            last_exc = exc
            time.sleep(0.25)
    raise RuntimeError(f"Server did not start within {timeout}s: {last_exc}")


@pytest.fixture(scope="function")
def e2e_app_server(tmp_path):
    """Start the Flask app on a fresh, temporary database for each test."""
    if os.environ.get("GENESIS_BASE_URL"):
        # User is pointing tests at an already-running server.
        yield os.environ["GENESIS_BASE_URL"]
        return

    port = _free_port()
    base_url = f"http://127.0.0.1:{port}"
    db_dir = str(tmp_path / "db")
    os.makedirs(db_dir, exist_ok=True)
    db_path = os.path.join(db_dir, "genesis-e2e.db")
    env = os.environ.copy()
    env.update(
        {
            "FLASK_ENV": "dev",
            "DATABASE_URL": f"sqlite:///{db_path}",
            "WTF_CSRF_ENABLED": "false",
        }
    )

    proc = subprocess.Popen(
        [sys.executable, "manage.py", "run", "--host", "127.0.0.1", "--port", str(port)],
        cwd=ROOT,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    try:
        _wait_for_server(f"{base_url}/api/v1/health", timeout=30)
        # Seed the fresh database.
        subprocess.run(
            [sys.executable, "seed.py"],
            cwd=ROOT,
            env=env,
            check=True,
            capture_output=True,
            text=True,
        )
        yield base_url
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
        shutil.rmtree(db_dir, ignore_errors=True)


@pytest.fixture
def login_as_test_user(page, e2e_app_server):
    """Navigate to the app and log in with the seeded ``test@genesis.local`` account."""
    page.goto(e2e_app_server)
    page.locator("[name='email']").fill("test@genesis.local")
    page.locator("[name='password']").fill("test123")
    page.locator("button[type='submit']").click()
    page.wait_for_url(lambda url: "/wizard" in url or url == f"{e2e_app_server}/")
