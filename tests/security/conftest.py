from collections.abc import Generator

import pytest
from playwright.sync_api import APIRequestContext, Page, Playwright

from src.api.client import ApiClient
from src.pages.search_results_page import SearchResultsPage


@pytest.fixture
def request_context(
    playwright: Playwright, base_url: str
) -> Generator[APIRequestContext, None, None]:
    context = playwright.request.new_context(base_url=base_url)
    yield context
    context.dispose()


@pytest.fixture
def api_client(request_context: APIRequestContext) -> ApiClient:
    return ApiClient(request_context)


@pytest.fixture
def search_results_page(page: Page, base_url: str) -> SearchResultsPage:
    results_page = SearchResultsPage(page)
    results_page.open(base_url)
    return results_page
