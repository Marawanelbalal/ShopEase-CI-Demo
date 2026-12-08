from flask import Flask
from controllers.user_controller import user_bp
from controllers.product_controller import product_bp

app = Flask(__name__)
app.register_blueprint(user_bp)
app.register_blueprint(product_bp)

if __name__ == "__main__":
    app.run(debug=False)
