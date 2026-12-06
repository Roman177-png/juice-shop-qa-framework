from playwright.sync_api import APIResponse

from src.api.client import ApiClient, bearer_header


class ReviewsService:
    def __init__(self, client: ApiClient) -> None:
        self._client = client

    def list_reviews(self, product_id: int) -> APIResponse:
        """List reviews for a product."""
        return self._client.get(f"/rest/products/{product_id}/reviews")

    def create_review(
        self, product_id: int, message: str, *, token: str | None = None
    ) -> APIResponse:
        """Create a review for a product."""
        return self._client.put(
            f"/rest/products/{product_id}/reviews",
            data={"message": message},
            headers=bearer_header(token),
        )
