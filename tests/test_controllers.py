
from unittest.mock import patch

from app import app
from models.product import Product
from models.user import User


def test_product_list_controller():

    fake_products = [
        Product(1, "Laptop", 1200),
        Product(2, "Mouse", 25)
    ]

    with patch(
        "controllers.product_controller.RepositoryFactory.create_repository"
    ) as mock_factory:

        mock_repo = mock_factory.return_value
        mock_repo.get_all.return_value = fake_products

        client = app.test_client()
        response = client.get("/products/")

    assert response.status_code == 200

    mock_factory.assert_called_once_with("product")
    mock_repo.get_all.assert_called_once()


def test_user_list_controller():

    fake_users = [
        User(1, "Alice", "alice@example.com"),
        User(2, "Bob", "bob@example.com")
    ]

    with patch(
        "controllers.user_controller.RepositoryFactory.create_repository"
    ) as mock_factory:

        mock_repo = mock_factory.return_value
        mock_repo.get_all.return_value = fake_users

        client = app.test_client()
        response = client.get("/users/")

    assert response.status_code == 200

    mock_factory.assert_called_once_with("user")
    mock_repo.get_all.assert_called_once()


def test_user_profile_controller():

    fake_user = User(1, "Alice", "alice@example.com")

    with patch(
        "controllers.user_controller.RepositoryFactory.create_repository"
    ) as mock_factory:

        mock_repo = mock_factory.return_value
        mock_repo.get_by_id.return_value = fake_user

        client = app.test_client()
        response = client.get("/users/1")

    assert response.status_code == 200

    mock_factory.assert_called_once_with("user")
    mock_repo.get_by_id.assert_called_once_with(1)
