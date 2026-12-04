import pytest
from playwright.sync_api import Page

from src.pages.login_page import LoginPage
from src.pages.search_results_page import SearchResultsPage


@pytest.fixture
def search_results_page(page: Page, base_url: str) -> SearchResultsPage:
    results_page = SearchResultsPage(page)
    results_page.open(base_url)
    return results_page


@pytest.fixture
def login_page(page: Page, base_url: str) -> LoginPage:
    page_object = LoginPage(page)
    page_object.open(base_url)
    return page_object
