from flask import Flask, request, jsonify

app = Flask(__name__)

orders = {}

@app.route("/orders", methods=["POST"])
def create_order():
    data = request.json
    order_id = str(len(orders) + 1)
    orders[order_id] = {"id": order_id, "item": data.get("item"), "quantity": data.get("quantity")}
    return jsonify(orders[order_id]), 201

@app.route("/orders/<order_id>", methods=["GET"])
def get_order(order_id):
    order = orders.get(order_id)
    if order:
        return jsonify(order), 200
    return jsonify({"error": "Order not found"}), 404

@app.route("/orders/<order_id>", methods=["PUT"])
def update_order(order_id):
    if order_id not in orders:
        return jsonify({"error": "Order not found"}), 404
    data = request.json
    orders[order_id]["item"] = data.get("item", orders[order_id]["item"])
    orders[order_id]["quantity"] = data.get("quantity", orders[order_id]["quantity"])
    return jsonify(orders[order_id]), 200

@app.route("/orders/<order_id>", methods=["DELETE"])
def delete_order(order_id):
    if order_id in orders:
        deleted = orders.pop(order_id)
        return jsonify(deleted), 200
    return jsonify({"error": "Order not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)
