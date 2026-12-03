from faker import Faker

_faker = Faker()


def build_credit_card() -> dict[str, str]:
    return {
        "name": _faker.name(),
        "number": _faker.credit_card_number(),
        "expiry_month": str(_faker.random_int(min=1, max=12)),
        "expiry_year": str(_faker.random_int(min=2027, max=2032)),
    }
