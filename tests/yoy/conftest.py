import os
import subprocess
import sys
import time
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

import pytest
from playwright.sync_api import Error as PlaywrightError, sync_playwright


AUTH_PROFILE = os.getenv("YOY_AUTH_PROFILE", "samsungs20ultra")
CHROME_CDP_PORT = os.getenv("YOY_AUTH_CDP_PORT", "9222")
CHROME_CDP_URL = f"http://127.0.0.1:{CHROME_CDP_PORT}"
CHROME_CDP_VERSION_URL = f"{CHROME_CDP_URL}/json/version"
CDP_START_SCRIPT = Path("scripts/open_chrome_cdp_auth_profile.py")
CDP_START_TIMEOUT_SECONDS = 15


def is_chrome_cdp_running() -> bool:
    try:
        with urlopen(CHROME_CDP_VERSION_URL, timeout=1):
            return True
    except URLError:
        return False


def start_chrome_cdp_profile():
    subprocess.Popen(
        [
            sys.executable,
            str(CDP_START_SCRIPT),
            "--profile",
            AUTH_PROFILE,
            "--port",
            CHROME_CDP_PORT,
        ]
    )

    deadline = time.monotonic() + CDP_START_TIMEOUT_SECONDS
    while time.monotonic() < deadline:
        if is_chrome_cdp_running():
            return
        time.sleep(0.5)

    pytest.fail(
        f"Chrome CDP did not start at {CHROME_CDP_URL}. "
        f"Run manually: {sys.executable} {CDP_START_SCRIPT} --profile {AUTH_PROFILE} --port {CHROME_CDP_PORT}"
    )


@pytest.fixture
def authenticated_page():
    if not is_chrome_cdp_running():
        start_chrome_cdp_profile()

    playwright = sync_playwright().start()
    try:
        browser = playwright.chromium.connect_over_cdp(CHROME_CDP_URL)
    except PlaywrightError as error:
        playwright.stop()
        pytest.fail(
            f"Cannot connect to Chrome at {CHROME_CDP_URL}. "
            f"Run: .\\.venv\\Scripts\\python.exe scripts\\open_chrome_cdp_auth_profile.py --profile {AUTH_PROFILE} --port {CHROME_CDP_PORT}. "
            f"Original error: {error}"
        )

    context = browser.contexts[0]
    page = context.new_page()
    yield page
    page.close()
    playwright.stop()
