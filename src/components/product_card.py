from playwright.sync_api import Locator


class ProductCard:
    def __init__(self, card: Locator) -> None:
        self.root = card

    def open_details(self) -> None:
        self.root.get_by_role(
            "button", name="Click for more information about the product"
        ).click()

    def add_to_basket(self) -> None:
        # The accessible name is translation-dependent; the Material icon ligature text is not.
        self.root.get_by_text("add_shopping_cart").click()
