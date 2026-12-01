from pathlib import Path

import pytest
from playwright.sync_api import Browser, Playwright

from src.utils.auth import obtain_token, persist_storage_state, register_customer
from src.utils.settings import Settings, get_settings

STORAGE_STATE_DIR = Path(__file__).resolve().parent.parent / "storage_state"


@pytest.fixture(scope="session")
def settings() -> Settings:
    return get_settings()


@pytest.fixture(scope="session")
def base_url(settings: Settings) -> str:
    return str(settings.base_url).rstrip("/")


@pytest.fixture
def browser_context_args(browser_context_args: dict[str, object]) -> dict[str, object]:
    return {**browser_context_args, "viewport": {"width": 1440, "height": 900}}


@pytest.fixture(scope="session")
def customer_storage_state(playwright: Playwright, browser: Browser, base_url: str) -> Path:
    email, password = register_customer(playwright, base_url)
    token = obtain_token(playwright, base_url, email, password)
    return persist_storage_state(browser, base_url, token, STORAGE_STATE_DIR, "customer")


@pytest.fixture(scope="session")
def admin_storage_state(
    playwright: Playwright, browser: Browser, base_url: str, settings: Settings
) -> Path:
    token = obtain_token(playwright, base_url, settings.admin_email, settings.admin_password)
    return persist_storage_state(browser, base_url, token, STORAGE_STATE_DIR, "admin")
