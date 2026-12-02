import re

from playwright.sync_api import Page


class NavigationComponent:
    def __init__(self, page: Page) -> None:
        self._page = page

    def open_search(self) -> None:
        self._page.get_by_role("button", name="Open search").click()

    def search(self, term: str) -> None:
        self.open_search()
        search_input = self._page.get_by_role("textbox")
        search_input.fill(term)
        search_input.press("Enter")

    def open_account_menu(self) -> None:
        self._page.get_by_role("button", name="Show/hide account menu").click()

    def go_to_login(self) -> None:
        self.open_account_menu()
        self._page.get_by_role("menuitem", name="Go to login page").click()

    def open_basket(self) -> None:
        self._page.get_by_role("button", name="Show the shopping cart").click()

    def basket_item_count(self) -> int:
        badge = self._page.get_by_role("button", name="Show the shopping cart").get_by_text(
            re.compile(r"^\d+$")
        )
        return int(badge.inner_text())
