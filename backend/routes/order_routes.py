from flask import Blueprint, request, jsonify
from models import db, Order, OrderItem, Product
from datetime import datetime

order_bp = Blueprint("orders", __name__)

@order_bp.route("/", methods=["POST"])
def create_order():
	data = request.json or {}
	items = data.get("items", [])
	payment_method = data.get("payment_method", "CASH")
	user_id = data.get("user_id")  # optional

	if not items:
		return jsonify({"error": "no items"}), 400

	order = Order(user_id=user_id, payment_method=payment_method, total_amount=0.0)
	db.session.add(order)
	db.session.flush()  # To get order.id before commit

	total = 0.0
	for it in items:
		pid = it.get("product_id")
		qty = int(it.get("quantity", 1))
		product = Product.query.get(pid)
		if not product:
			db.session.rollback()
			return jsonify({"error": f"product {pid} not found"}), 400
		price = product.price * qty
		oi = OrderItem(order_id=order.id, product_id=pid, quantity=qty, price=price)
		db.session.add(oi)
		total += price

	order.total_amount = total
	db.session.commit()
	return jsonify({"order_id": order.id, "total": total}), 201

@order_bp.route("/<int:order_id>", methods=["GET"])
def get_order(order_id):
	order = Order.query.get_or_404(order_id)
	return jsonify({
		"id": order.id,
		"total_amount": order.total_amount,
		"payment_method": order.payment_method,
		"created_at": order.created_at.isoformat(),
		"items": [
			{"product_id": it.product_id, "quantity": it.quantity, "price": it.price}
			for it in order.items
		]
	}), 200

@order_bp.route("/", methods=["GET"])
def list_orders():
	orders = Order.query.all()
	result = []
	for order in orders:
		result.append({
			"id": order.id,
			"total_amount": order.total_amount,
			"payment_method": order.payment_method,
			"created_at": order.created_at.isoformat(),
			"items": [{"product_id": it.product_id, "quantity": it.quantity, "price": it.price}
					  for it in order.items]
		})
	return jsonify(result)