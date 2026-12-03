from playwright.sync_api import Page


class AddressSelectPage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def add_new_address(self) -> None:
        """Navigate to the new-address form."""
        self.page.get_by_role("link", name="Add New Address").click()

    def select_first_address(self) -> None:
        """Select the first address in the list."""
        self.page.get_by_role("radio").first.click()

    def proceed(self) -> None:
        """Continue to delivery method selection."""
        self.page.get_by_role("button", name="Continue").click()
