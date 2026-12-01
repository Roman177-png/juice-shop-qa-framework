import pytest

from src.api.basket_service import BasketService
from src.data.basket_factory import build_basket_quantity
from src.models.user import Authentication


@pytest.mark.api
def test_customer_can_add_item_to_basket(
    basket_service: BasketService, authenticated_customer: Authentication, sample_product_id: int
) -> None:
    assert authenticated_customer.bid is not None
    quantity = build_basket_quantity()

    response = basket_service.add_item(
        authenticated_customer.bid,
        sample_product_id,
        quantity,
        token=authenticated_customer.token,
    )

    assert response.status == 200

    basket_response = basket_service.get_basket(
        authenticated_customer.bid, token=authenticated_customer.token
    )
    assert basket_response.status == 200
    products = basket_response.json()["data"]["Products"]
    assert any(product["id"] == sample_product_id for product in products)


@pytest.mark.api
def test_customer_can_remove_item_from_basket(
    basket_service: BasketService, authenticated_customer: Authentication, sample_product_id: int
) -> None:
    assert authenticated_customer.bid is not None

    add_response = basket_service.add_item(
        authenticated_customer.bid, sample_product_id, 1, token=authenticated_customer.token
    )
    basket_item_id = add_response.json()["data"]["id"]

    delete_response = basket_service.delete_item(
        basket_item_id, token=authenticated_customer.token
    )

    assert delete_response.status == 200


@pytest.mark.api
def test_add_basket_item_without_authentication_returns_401(
    basket_service: BasketService, sample_product_id: int
) -> None:
    response = basket_service.add_item(1, sample_product_id, 1, token=None)

    assert response.status == 401
