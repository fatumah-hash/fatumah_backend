from flask import Blueprint, jsonify
from db import get_db

products_bp = Blueprint("products", __name__)

@products_bp.route("/products")
def get_products():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    return jsonify(products)
