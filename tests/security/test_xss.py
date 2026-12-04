import pytest

from src.pages.search_results_page import SearchResultsPage


@pytest.mark.security
def test_xss_payload_in_search_is_rendered_unsanitized(
    search_results_page: SearchResultsPage,
) -> None:
    payload = "<iframe src=\"javascript:alert('xss')\">"

    search_results_page.search(payload)

    search_value = search_results_page.page.locator("#searchValue")
    # The search term is bound via Angular's [innerHTML] without sanitization (DOM XSS).
    assert "<iframe" in search_value.inner_html()
