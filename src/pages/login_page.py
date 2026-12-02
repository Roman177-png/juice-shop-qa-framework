from src.pages.base_page import BasePage


class LoginPage(BasePage):
    def open(self, base_url: str) -> None:
        """Navigate to the storefront and open the login page via the account menu."""
        self.page.goto(base_url)
        self.dialogs.dismiss_all()
        self.navigation.go_to_login()

    def login(self, email: str, password: str) -> None:
        """Submit the login form with the given credentials."""
        self.page.get_by_label("Text field for the login email").fill(email)
        self.page.get_by_label("Text field for the login password").fill(password)
        self.page.get_by_role("button", name="Login").click()
