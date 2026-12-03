from playwright.sync_api import Page


class OrderSummaryPage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def place_order(self) -> None:
        """Complete the purchase."""
        self.page.get_by_role("button", name="Complete your purchase").click()
