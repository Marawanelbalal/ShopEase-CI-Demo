
from pathlib import Path

from core.csv_reader import CSVReader
from models.product import Product


DATA_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "products.csv"
)


class ProductRepository:

    def __init__(self):
        self.file = CSVReader()

    def get_all(self):

        rows = self.file.read_file(DATA_FILE)

        products = []

        for row in rows:
            product = Product(
                row["id"],
                row["name"],
                row["price"]
            )

            products.append(product)

        return products

    def get_by_id(self, id):

        products = self.get_all()

        for product in products:
            if product.id == id:
                return product

        return None
