
import pytest

from repositories.repository_factory import RepositoryFactory
from repositories.product_repository import ProductRepository
from repositories.user_repository import UserRepository


def test_factory_creates_product_repository():

    repo = RepositoryFactory.create_repository("product")

    assert isinstance(repo, ProductRepository)


def test_factory_creates_user_repository():

    repo = RepositoryFactory.create_repository("user")

    assert isinstance(repo, UserRepository)


def test_factory_unknown_repository_type():

    with pytest.raises(ValueError, match="Unknown repository type"):
        RepositoryFactory.create_repository("unknown")
