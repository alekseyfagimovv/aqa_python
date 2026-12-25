from faker import Faker

fake = Faker()

def random_item_title() -> str:
    return f"Item_{fake.word()}_{fake.random_int(100, 999)}"
