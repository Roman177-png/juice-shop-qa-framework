import pytest

from src.pages.product_details_dialog import ProductDetailsDialog
from src.pages.search_results_page import SearchResultsPage


@pytest.mark.ui
def test_product_details_dialog_shows_selected_product(
    search_results_page: SearchResultsPage, sample_product_name: str
) -> None:
    search_results_page.search(sample_product_name)
    card = search_results_page.product_card(sample_product_name)

    card.open_details()

    dialog = ProductDetailsDialog(search_results_page.page)
    assert dialog.heading() == sample_product_name
    dialog.close()
