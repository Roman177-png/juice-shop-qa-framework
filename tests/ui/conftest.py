import pytest
from playwright.sync_api import Page, Playwright

from src.api.client import ApiClient
from src.api.products_service import ProductsService
from src.models.common import Envelope
from src.models.product import Product
from src.pages.login_page import LoginPage
from src.pages.search_results_page import SearchResultsPage
from src.utils.auth import register_customer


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


@pytest.fixture
def registered_user_credentials(playwright: Playwright, base_url: str) -> tuple[str, str]:
    return register_customer(playwright, base_url)


@pytest.fixture
def sample_product_name(playwright: Playwright, base_url: str) -> str:
    context = playwright.request.new_context(base_url=base_url)
    try:
        products_service = ProductsService(ApiClient(context))
        envelope = Envelope[list[Product]].model_validate(products_service.list_products().json())
    finally:
        context.dispose()
    return envelope.data[0].name
