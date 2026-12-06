from collections.abc import Generator

import pytest
from playwright.sync_api import APIRequestContext, Playwright

from src.api.basket_service import BasketService
from src.api.client import ApiClient
from src.api.orders_service import OrdersService
from src.api.products_service import ProductsService
from src.api.reviews_service import ReviewsService
from src.api.users_service import UsersService
from src.data.user_factory import build_registration_request
from src.models.common import Envelope
from src.models.product import Product
from src.models.user import (
    Authentication,
    LoginRequest,
    LoginResponse,
    SecurityQuestion,
    UserRegistrationRequest,
)


@pytest.fixture
def request_context(
    playwright: Playwright, base_url: str
) -> Generator[APIRequestContext, None, None]:
    context = playwright.request.new_context(base_url=base_url)
    yield context
    context.dispose()


@pytest.fixture
def api_client(request_context: APIRequestContext) -> ApiClient:
    return ApiClient(request_context)


@pytest.fixture
def users_service(api_client: ApiClient) -> UsersService:
    return UsersService(api_client)


@pytest.fixture
def products_service(api_client: ApiClient) -> ProductsService:
    return ProductsService(api_client)


@pytest.fixture
def security_question(users_service: UsersService) -> SecurityQuestion:
    response = users_service.get_security_questions()
    envelope = Envelope[list[SecurityQuestion]].model_validate(response.json())
    return envelope.data[0]


@pytest.fixture
def registration_request(security_question: SecurityQuestion) -> UserRegistrationRequest:
    return build_registration_request(security_question)


@pytest.fixture
def registered_user(
    users_service: UsersService, registration_request: UserRegistrationRequest
) -> UserRegistrationRequest:
    response = users_service.register(registration_request)
    assert response.status == 201
    return registration_request


@pytest.fixture
def basket_service(api_client: ApiClient) -> BasketService:
    return BasketService(api_client)


@pytest.fixture
def reviews_service(api_client: ApiClient) -> ReviewsService:
    return ReviewsService(api_client)


@pytest.fixture
def orders_service(api_client: ApiClient) -> OrdersService:
    return OrdersService(api_client)


@pytest.fixture
def sample_product_id(products_service: ProductsService) -> int:
    envelope = Envelope[list[Product]].model_validate(products_service.list_products().json())
    return envelope.data[0].id


@pytest.fixture
def authenticated_customer(
    users_service: UsersService, registered_user: UserRegistrationRequest
) -> Authentication:
    response = users_service.login(
        LoginRequest(email=registered_user.email, password=registered_user.password)
    )
    assert response.status == 200
    return LoginResponse.model_validate(response.json()).authentication
