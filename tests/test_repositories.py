
from unittest.mock import patch

from core.csv_reader import CSVReader
from repositories.product_repository import ProductRepository
from repositories.user_repository import UserRepository


def test_product_repository_get_all():

    fake_data = [
        {"id": "1", "name": "Laptop", "price": "1200"},
        {"id": "2", "name": "Mouse", "price": "25"}
    ]

    with patch.object(
        CSVReader,
        "read_file",
        return_value=fake_data
    ):
        repo = ProductRepository()
        products = repo.get_all()

    assert len(products) == 2
    assert products[0].name == "Laptop"
    assert products[1].name == "Mouse"
    assert products[0].price == 1200.0


def test_product_repository_get_by_id():

    fake_data = [
        {"id": "1", "name": "Laptop", "price": "1200"},
        {"id": "2", "name": "Mouse", "price": "25"}
    ]

    with patch.object(
        CSVReader,
        "read_file",
        return_value=fake_data
    ):
        repo = ProductRepository()
        product = repo.get_by_id(2)

    assert product is not None
    assert product.id == 2
    assert product.name == "Mouse"


def test_product_repository_get_by_id_not_found():

    fake_data = [
        {"id": "1", "name": "Laptop", "price": "1200"}
    ]

    with patch.object(
        CSVReader,
        "read_file",
        return_value=fake_data
    ):
        repo = ProductRepository()
        product = repo.get_by_id(99)

    assert product is None


def test_user_repository_get_all():

    fake_data = [
        {"id": "1", "name": "Alice", "email": "alice@example.com"},
        {"id": "2", "name": "Bob", "email": "bob@example.com"}
    ]

    with patch.object(
        CSVReader,
        "read_file",
        return_value=fake_data
    ):
        repo = UserRepository()
        users = repo.get_all()

    assert len(users) == 2
    assert users[0].name == "Alice"
    assert users[1].email == "bob@example.com"


def test_user_repository_get_by_id():

    fake_data = [
        {"id": "1", "name": "Alice", "email": "alice@example.com"},
        {"id": "2", "name": "Bob", "email": "bob@example.com"}
    ]

    with patch.object(
        CSVReader,
        "read_file",
        return_value=fake_data
    ):
        repo = UserRepository()
        user = repo.get_by_id(1)

    assert user is not None
    assert user.id == 1
    assert user.name == "Alice"


def test_user_repository_get_by_id_not_found():

    fake_data = [
        {"id": "1", "name": "Alice", "email": "alice@example.com"}
    ]

    with patch.object(
        CSVReader,
        "read_file",
        return_value=fake_data
    ):
        repo = UserRepository()
        user = repo.get_by_id(99)

    assert user is None
