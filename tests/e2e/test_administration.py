from pathlib import Path

import pytest
from playwright.sync_api import Browser, expect

from src.components.dialogs import DialogDismisser
from src.utils.settings import Settings


@pytest.mark.e2e
def test_admin_can_view_registered_users(
    browser: Browser, admin_storage_state: Path, base_url: str, settings: Settings
) -> None:
    context = browser.new_context(storage_state=str(admin_storage_state))
    page = context.new_page()
    page.goto(f"{base_url}/#/administration")
    DialogDismisser(page).dismiss_all()

    expect(page.get_by_role("heading", name="Administration")).to_be_visible()
    expect(page.get_by_role("cell", name=settings.admin_email)).to_be_visible()

    context.close()


@pytest.mark.e2e
def test_non_admin_cannot_access_administration_page(
    browser: Browser, customer_storage_state: Path, base_url: str
) -> None:
    context = browser.new_context(storage_state=str(customer_storage_state))
    page = context.new_page()
    page.goto(f"{base_url}/#/administration")
    DialogDismisser(page).dismiss_all()

    expect(page.get_by_role("heading", name="Administration")).not_to_be_visible()

    context.close()
