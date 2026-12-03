from faker import Faker

_faker = Faker()


def build_address() -> dict[str, str]:
    return {
        "name": _faker.name(),
        "country": _faker.country(),
        "mobile_number": _faker.numerify("##########"),
        "zip_code": _faker.postcode(),
        "address": _faker.street_address(),
        "city": _faker.city(),
        "state": _faker.state(),
    }
