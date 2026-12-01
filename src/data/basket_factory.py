from faker import Faker

_faker = Faker()


def build_basket_quantity(*, minimum: int = 1, maximum: int = 5) -> int:
    return _faker.random_int(min=minimum, max=maximum)
