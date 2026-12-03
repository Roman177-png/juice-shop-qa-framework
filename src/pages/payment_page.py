from playwright.sync_api import Page


class PaymentPage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def select_first_card(self) -> None:
        """Select the first saved payment card."""
        self.page.get_by_role("radio").first.click()

    def proceed(self) -> None:
        """Continue to the order review."""
        self.page.get_by_role("button", name="Proceed to review").click()
