from playwright.sync_api import Page


class ProductDetailsDialog:
    def __init__(self, page: Page) -> None:
        self._dialog = page.get_by_role("dialog")

    def heading(self) -> str:
        """Return the product name shown in the open details dialog."""
        return self._dialog.get_by_role("heading").inner_text()

    def close(self) -> None:
        """Close the product details dialog."""
        self._dialog.get_by_role("button", name="Close Dialog").click()
