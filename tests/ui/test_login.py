import pytest
from playwright.sync_api import expect

from src.pages.login_page import LoginPage


@pytest.mark.ui
@pytest.mark.parametrize("scenario", ["valid_credentials", "wrong_password", "unknown_email"])
def test_login_with_various_credentials(
    login_page: LoginPage, registered_user_credentials: tuple[str, str], scenario: str
) -> None:
    email, password = registered_user_credentials
    credentials = {
        "valid_credentials": (email, password),
        "wrong_password": (email, "wrong-password"),
        "unknown_email": ("unknown-user@example.com", "whatever"),
    }[scenario]

    login_page.login(*credentials)

    if scenario == "valid_credentials":
        login_page.navigation.open_account_menu()
        expect(login_page.page.get_by_role("menuitem", name="Logout")).to_be_visible()
    else:
        expect(login_page.page.get_by_role("alert")).to_be_visible()
