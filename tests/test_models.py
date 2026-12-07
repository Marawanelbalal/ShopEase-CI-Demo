
from models.user import User
from models.product import Product


def test_user_creation():
    user = User("1", "Alice", "alice@example.com")

    assert user.id == 1
    assert user.name == "Alice"
    assert user.email == "alice@example.com"


def test_user_id_is_integer():
    user = User("10", "Bob", "bob@example.com")

    assert isinstance(user.id, int)


def test_product_creation():
    product = Product("1", "Laptop", "1200")

    assert product.id == 1
    assert product.name == "Laptop"
    assert product.price == 1200.0


def test_product_id_is_integer():
    product = Product("2", "Mouse", "25")

    assert isinstance(product.id, int)


def test_product_price_is_float():
    product = Product("2", "Mouse", "25")

    assert isinstance(product.price, float)
