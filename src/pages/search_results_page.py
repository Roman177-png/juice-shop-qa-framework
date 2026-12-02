from src.components.product_card import ProductCard
from src.pages.base_page import BasePage


class SearchResultsPage(BasePage):
    def open(self, base_url: str) -> None:
        """Navigate to the storefront landing page, which doubles as the all-products view."""
        self.page.goto(base_url)
        self.dialogs.dismiss_all()

    def search(self, term: str) -> None:
        """Search the storefront catalog for the given term."""
        self.navigation.search(term)

    def product_card(self, name: str) -> ProductCard:
        """Return the product tile matching the given exact product name."""
        card = self.page.get_by_role("article").filter(has_text=name)
        return ProductCard(card)

    def has_results(self) -> bool:
        """Return whether the current search produced at least one product tile."""
        return self.page.get_by_role("article").count() > 0
