import pytest

from src.api.reviews_service import ReviewsService
from src.data.review_factory import build_review_message
from src.models.user import Authentication


@pytest.mark.api
def test_get_reviews_returns_a_list(reviews_service: ReviewsService, sample_product_id: int) -> None:
    response = reviews_service.list_reviews(sample_product_id)

    assert response.status == 200
    assert isinstance(response.json()["data"], list)


@pytest.mark.api
def test_customer_can_create_a_review(
    reviews_service: ReviewsService, authenticated_customer: Authentication, sample_product_id: int
) -> None:
    message = build_review_message()

    response = reviews_service.create_review(
        sample_product_id, message, token=authenticated_customer.token
    )

    assert response.status == 201

    reviews = reviews_service.list_reviews(sample_product_id).json()["data"]
    assert any(review["message"] == message for review in reviews)


@pytest.mark.api
def test_create_review_without_authentication_returns_401(
    reviews_service: ReviewsService, sample_product_id: int
) -> None:
    response = reviews_service.create_review(
        sample_product_id, build_review_message(), token=None
    )

    assert response.status == 401
