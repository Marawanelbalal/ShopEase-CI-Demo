from repositories.product_repository import ProductRepository
from repositories.user_repository import UserRepository


class RepositoryFactory:

    @staticmethod
    def create_repository(repository_type):

        if repository_type == "product":
            return ProductRepository()

        elif repository_type == "user":
            return UserRepository()

        else:
            raise ValueError("Unknown repository type")