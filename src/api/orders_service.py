from playwright.sync_api import APIResponse

from src.api.client import ApiClient


class OrdersService:
    def __init__(self, client: ApiClient) -> None:
        self._client = client

    def track_order(self, order_id: str) -> APIResponse:
        """Look up an order by its tracking id."""
        return self._client.get(f"/rest/track-order/{order_id}")
