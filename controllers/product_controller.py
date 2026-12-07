from flask import Blueprint, render_template
from models.product import Product
from repositories.repository_factory import RepositoryFactory

product_bp = Blueprint("product", __name__, url_prefix="/products")

@product_bp.route("/")
def list_products():
    repo = RepositoryFactory.create_repository("product")
    products = repo.get_all()
    return render_template("product/list.html", products=products)
