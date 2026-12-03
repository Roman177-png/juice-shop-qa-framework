from playwright.sync_api import Page


class PaymentMethodPage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def add_new_card(self, card: dict[str, str]) -> None:
        """Add a new credit card and save it."""
        self.page.get_by_role("button", name="Add new card").click()
        self.page.get_by_label("Name", exact=True).fill(card["name"])
        self.page.get_by_label("Card Number", exact=True).fill(card["number"])
        self.page.get_by_label("Expiry Month", exact=True).select_option(card["expiry_month"])
        self.page.get_by_label("Expiry Year", exact=True).select_option(card["expiry_year"])
        self.page.get_by_role("button", name="Submit").click()
