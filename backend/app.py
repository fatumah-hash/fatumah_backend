from flask import Flask
from routes.products import products_bp

app = Flask(__name__)

app.register_blueprint(products_bp)

app.run(debug=True)
