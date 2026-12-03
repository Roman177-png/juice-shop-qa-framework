from playwright.sync_api import Page


class DeliveryMethodPage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def select_first_option(self) -> None:
        """Select the first available delivery method."""
        self.page.get_by_role("radio").first.click()

    def proceed(self) -> None:
        """Continue to payment selection."""
        self.page.get_by_role("button", name="Proceed to delivery method selection").click()
