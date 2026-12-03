from playwright.sync_api import Page


class AddressCreatePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def fill_and_submit(self, address: dict[str, str]) -> None:
        """Fill the new-address form and submit it."""
        self.page.get_by_label("Name", exact=True).fill(address["name"])
        self.page.get_by_label("Country", exact=True).fill(address["country"])
        self.page.get_by_label("Mobile Number", exact=True).fill(address["mobile_number"])
        self.page.get_by_label("ZIP Code", exact=True).fill(address["zip_code"])
        self.page.locator("#address").fill(address["address"])
        self.page.get_by_label("City", exact=True).fill(address["city"])
        self.page.get_by_label("State", exact=True).fill(address["state"])
        self.page.get_by_role("button", name="Submit").click()
