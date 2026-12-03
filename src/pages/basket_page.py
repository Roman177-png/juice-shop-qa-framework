from src.pages.base_page import BasePage


class BasketPage(BasePage):
    def contains_product(self, name: str) -> bool:
        """Return whether a basket row for the given product name is present."""
        return self.page.get_by_role("cell", name=name).count() > 0

    def total_price_text(self) -> str:
        """Return the rendered basket total price text."""
        # No accessible name is exposed for the total; #price is the app's own stable hook.
        return self.page.locator("#price").inner_text()

    def proceed_to_checkout(self) -> None:
        """Proceed from the basket to the address selection step."""
        self.page.get_by_role("button", name="Checkout", exact=True).click()
