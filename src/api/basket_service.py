from playwright.sync_api import APIResponse

from src.api.client import ApiClient, bearer_header


class BasketService:
    def __init__(self, client: ApiClient) -> None:
        self._client = client

    def get_basket(self, basket_id: int, *, token: str) -> APIResponse:
        """Fetch a basket and its items by id."""
        return self._client.get(f"/rest/basket/{basket_id}", headers=bearer_header(token))

    def add_item(
        self, basket_id: int, product_id: int, quantity: int, *, token: str | None = None
    ) -> APIResponse:
        """Add a product to a basket."""
        payload = {"BasketId": basket_id, "ProductId": product_id, "quantity": quantity}
        return self._client.post("/api/BasketItems", data=payload, headers=bearer_header(token))

    def delete_item(self, basket_item_id: int, *, token: str) -> APIResponse:
        """Remove a basket item by id."""
        return self._client.delete(
            f"/api/BasketItems/{basket_item_id}", headers=bearer_header(token)
        )
