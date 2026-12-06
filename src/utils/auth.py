from pathlib import Path

from playwright.sync_api import Browser, Playwright

from src.api.client import ApiClient
from src.api.users_service import UsersService
from src.data.user_factory import build_registration_request
from src.models.common import Envelope
from src.models.user import Authentication, LoginResponse, SecurityQuestion


def log_in(playwright: Playwright, base_url: str, email: str, password: str) -> Authentication:
    """Log in via the API and return the full authentication payload."""
    context = playwright.request.new_context(base_url=base_url)
    try:
        response = context.post("/rest/user/login", data={"email": email, "password": password})
        login_response = LoginResponse.model_validate(response.json())
    finally:
        context.dispose()
    return login_response.authentication


def obtain_token(playwright: Playwright, base_url: str, email: str, password: str) -> str:
    """Log in via the API and return the JWT for the given credentials."""
    return log_in(playwright, base_url, email, password).token


def register_customer(playwright: Playwright, base_url: str) -> tuple[str, str]:
    """Register a fresh customer account via the API and return its (email, password)."""
    context = playwright.request.new_context(base_url=base_url)
    try:
        client = ApiClient(context)
        users_service = UsersService(client)
        questions = (
            Envelope[list[SecurityQuestion]]
            .model_validate(users_service.get_security_questions().json())
            .data
        )
        registration = build_registration_request(questions[0])
        response = users_service.register(registration)
        assert response.status == 201, response.text()
    finally:
        context.dispose()
    return registration.email, registration.password


def persist_storage_state(
    browser: Browser, base_url: str, token: str, storage_dir: Path, role: str
) -> Path:
    """Inject a JWT into localStorage and persist the resulting browser storage state."""
    storage_dir.mkdir(parents=True, exist_ok=True)
    path = storage_dir / f"{role}.json"
    context = browser.new_context()
    page = context.new_page()
    # Juice Shop's Angular app reads the bearer token from this localStorage key.
    page.goto(base_url)
    page.evaluate("value => localStorage.setItem('token', value)", token)
    context.storage_state(path=str(path))
    context.close()
    return path
