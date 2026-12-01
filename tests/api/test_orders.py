import pytest

from src.api.orders_service import OrdersService


@pytest.mark.api
def test_tracking_an_unknown_order_returns_not_found(orders_service: OrdersService) -> None:
    response = orders_service.track_order("unknown-order-id")

    assert response.status == 404
