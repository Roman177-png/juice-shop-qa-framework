import pytest

from src.pages.login_page import LoginPage
from src.pages.product_details_dialog import ProductDetailsDialog
from src.pages.search_results_page import SearchResultsPage
from src.utils.visual_regression import assert_matches_baseline


@pytest.mark.visual
def test_login_page_matches_baseline(login_page: LoginPage) -> None:
    assert_matches_baseline(login_page.page, "login_page")


@pytest.mark.visual
def test_product_details_dialog_matches_baseline(
    search_results_page: SearchResultsPage, sample_product_name: str
) -> None:
    search_results_page.search(sample_product_name)
    card = search_results_page.product_card(sample_product_name)
    card.open_details()

    dialog = ProductDetailsDialog(search_results_page.page)
    slug = sample_product_name.lower().replace(" ", "-")
    assert_matches_baseline(dialog.root, f"product-details-{slug}")
