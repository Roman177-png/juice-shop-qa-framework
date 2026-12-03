import pytest
from playwright.sync_api import Page

from src.data.address_factory import build_address
from src.data.payment_card_factory import build_credit_card
from src.pages.address_create_page import AddressCreatePage
from src.pages.address_select_page import AddressSelectPage
from src.pages.basket_page import BasketPage
from src.pages.delivery_method_page import DeliveryMethodPage
from src.pages.order_completion_page import OrderCompletionPage
from src.pages.order_summary_page import OrderSummaryPage
from src.pages.payment_method_page import PaymentMethodPage
from src.pages.payment_page import PaymentPage


@pytest.mark.e2e
def test_customer_can_complete_a_full_checkout(
    checkout_ready_page: tuple[Page, str], base_url: str
) -> None:
    page, product_name = checkout_ready_page

    page.goto(f"{base_url}/#/basket")
    basket_page = BasketPage(page)
    basket_page.dialogs.dismiss_all()
    assert basket_page.contains_product(product_name)

    basket_page.proceed_to_checkout()

    address_select = AddressSelectPage(page)
    address_select.add_new_address()
    AddressCreatePage(page).fill_and_submit(build_address())
    address_select.select_first_address()
    address_select.proceed()

    delivery = DeliveryMethodPage(page)
    delivery.select_first_option()
    delivery.proceed()

    PaymentMethodPage(page).add_new_card(build_credit_card())
    payment = PaymentPage(page)
    payment.select_first_card()
    payment.proceed()

    OrderSummaryPage(page).place_order()

    completion = OrderCompletionPage(page)
    assert completion.confirmation_heading_visible()
