import pytest
from playwright.sync_api import expect

from src.pages.search_results_page import SearchResultsPage


@pytest.mark.ui
def test_search_returns_matching_product(
    search_results_page: SearchResultsPage, sample_product_name: str
) -> None:
    search_results_page.search(sample_product_name)

    card = search_results_page.product_card(sample_product_name)

    expect(card.root).to_be_visible()


@pytest.mark.ui
def test_search_with_no_matches_shows_no_results(search_results_page: SearchResultsPage) -> None:
    search_results_page.search("no-such-product-xyz-123")

    assert not search_results_page.has_results()
