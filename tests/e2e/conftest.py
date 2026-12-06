from collections.abc import Generator
from pathlib import Path

import pytest
from playwright.sync_api import Browser, Page, Playwright

from src.api.basket_service import BasketService
from src.api.client import ApiClient
from src.api.products_service import ProductsService
from src.data.basket_factory import build_basket_quantity
from src.models.common import Envelope
from src.models.product import Product
from src.utils.auth import log_in, persist_storage_state, register_customer


@pytest.fixture
def checkout_ready_page(
    playwright: Playwright, browser: Browser, base_url: str, tmp_path: Path
) -> Generator[tuple[Page, str], None, None]:
    email, password = register_customer(playwright, base_url)
    authentication = log_in(playwright, base_url, email, password)
    assert authentication.bid is not None

    api_context = playwright.request.new_context(base_url=base_url)
    try:
        client = ApiClient(api_context)
        product = (
            Envelope[list[Product]]
            .model_validate(ProductsService(client).list_products().json())
            .data[0]
        )
        basket_response = BasketService(client).add_item(
            authentication.bid, product.id, build_basket_quantity(), token=authentication.token
        )
        assert basket_response.status == 200
    finally:
        api_context.dispose()

    storage_state_path = persist_storage_state(
        browser, base_url, authentication.token, tmp_path, "checkout-customer"
    )
    context = browser.new_context(storage_state=str(storage_state_path))
    page = context.new_page()
    yield page, product.name
    context.close()
