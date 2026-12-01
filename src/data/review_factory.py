from faker import Faker

_faker = Faker()


def build_review_message() -> str:
    return _faker.sentence(nb_words=8)
