import pytest

from src.api.client import ApiClient


@pytest.mark.security
def test_listing_all_users_without_authentication_is_rejected(api_client: ApiClient) -> None:
    # Only /api/Products and /api/Quantitys are whitelisted as public; every other
    # /api/* model, including Users, requires an authenticated request.
    response = api_client.get("/api/Users")

    assert response.status == 401
