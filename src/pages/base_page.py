from playwright.sync_api import Page

from src.components.dialogs import DialogDismisser
from src.components.navigation import NavigationComponent


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.navigation = NavigationComponent(page)
        self.dialogs = DialogDismisser(page)
