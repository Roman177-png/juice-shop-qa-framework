from playwright.sync_api import Page


class OrderCompletionPage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def confirmation_heading_visible(self) -> bool:
        """Return whether the purchase confirmation heading is visible."""
        return self.page.get_by_role("heading", name="Thank you for your purchase!").is_visible()
