import pytest

from src.pages.basket_page import BasketPage
from src.pages.login_page import LoginPage
from src.pages.search_results_page import SearchResultsPage


@pytest.mark.ui
def test_logged_in_customer_can_add_product_to_basket(
    login_page: LoginPage,
    registered_user_credentials: tuple[str, str],
    sample_product_name: str,
) -> None:
    email, password = registered_user_credentials
    login_page.login(email, password)

    results_page = SearchResultsPage(login_page.page)
    results_page.search(sample_product_name)
    card = results_page.product_card(sample_product_name)
    card.add_to_basket()

    results_page.navigation.open_basket()
    basket_page = BasketPage(login_page.page)
    assert basket_page.contains_product(sample_product_name)
