from flask import Blueprint, request, jsonify 
from models import db, Product

product_bp = Blueprint("products", __name__)
@product_bp.route("/", methods=["GET"])
def list_products():
	prods = Product.query.all()
	return jsonify([{"id": p.id, "name": p.name, "price": p.price, "image_url": p.image_url} for p in prods]), 200

@product_bp.route("/", methods=["POST"])
def add_product():
	data = request.json or {}
	name = data.get("name")
	price = float(data.get("price", 0))
	image_url = data.get("image_url")
	if not name:
		return jsonify({"error": "name required"}), 400
	p = Product(name=name, price=price, image_url=image_url)
	db.session.add(p)
	db.session.commit()
	return jsonify({"id": p.id}), 201

def add_product():
	data = request.json or {}
	name = data.get("name")
	price = float(data.get("price", 0))
	image_url = data.get("image_url")
	if not name:
		return jsonify({"error": "name required"}), 400
	p = Product(name=name, price=price, image_url=image_url)
	db.session.add(p)
	db.session.commit()
	return jsonify({"id": p.id}), 201

@product_bp.route("/<int:pid>", methods=["PUT"])
def update_product(pid):
	p = Product.query.get_or_404(pid)
	data = request.json or {}
	p.name = data.get("name", p.name)
	p.price = float(data.get("price", p.price))
	p.image_url = data.get("image_url", p.image_url)
	db.session.commit()
	return jsonify({"message": "updated"})

@product_bp.route("/<int:pid>", methods=["DELETE"])
def delete_product(pid):
	p = Product.query.get_or_404(pid)
	db.session.delete(p)
	db.session.commit()
	return jsonify({"message": "deleted"})

@product_bp.route("/<int:pid>", methods=["GET"])
def get_product(pid):
    p = Product.query.get_or_404(pid)
    return jsonify({"id": p.id, "name": p.name, "price": p.price, "image_url": p.image_url}), 200
