import pytest

from src.pages.login_page import LoginPage
from src.pages.search_results_page import SearchResultsPage
from src.utils.accessibility import assert_no_critical_accessibility_violations


@pytest.mark.a11y
def test_landing_page_has_no_critical_violations(search_results_page: SearchResultsPage) -> None:
    assert_no_critical_accessibility_violations(search_results_page.page)


@pytest.mark.a11y
def test_login_page_has_no_critical_violations(login_page: LoginPage) -> None:
    assert_no_critical_accessibility_violations(login_page.page)


@pytest.mark.a11y
def test_basket_page_has_no_critical_violations(search_results_page: SearchResultsPage) -> None:
    search_results_page.navigation.open_basket()

    assert_no_critical_accessibility_violations(search_results_page.page)
