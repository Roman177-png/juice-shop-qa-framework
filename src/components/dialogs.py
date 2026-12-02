import contextlib

from playwright.sync_api import Locator, Page
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError


class DialogDismisser:
    def __init__(self, page: Page) -> None:
        self._page = page

    def dismiss_welcome_banner(self) -> None:
        self._dismiss(self._page.get_by_role("button", name="Close Welcome Banner"))

    def dismiss_cookie_consent(self) -> None:
        # Rendered by the third-party cookieconsent library, outside Angular's templates.
        self._dismiss(self._page.get_by_text("Me want it!", exact=True))

    def dismiss_all(self) -> None:
        self.dismiss_welcome_banner()
        self.dismiss_cookie_consent()

    @staticmethod
    def _dismiss(locator: Locator) -> None:
        with contextlib.suppress(PlaywrightTimeoutError):
            locator.click(timeout=3000)
