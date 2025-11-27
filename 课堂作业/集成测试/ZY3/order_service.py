from flask import Flask, request, jsonify
import requests

app = Flask(__name__)
orders = {}

USER_SERVICE_URL = "http://127.0.0.1:5001"

@app.route("/orders", methods=["POST"])
def create_order():
    data = request.json
    user_id = data["user_id"]

    # 调用用户服务验证用户是否存在
    response = requests.get(f"{USER_SERVICE_URL}/users/{user_id}")
    if response.status_code != 200:
        return jsonify({"error": "Invalid user"}), 400

    order_id = str(len(orders) + 1)
    orders[order_id] = {"id": order_id, "user_id": user_id, "item": data["item"]}
    return jsonify(orders[order_id]), 201

@app.route("/orders/<order_id>", methods=["GET"])
def get_order(order_id):
    order = orders.get(order_id)
    if order:
        return jsonify(order), 200
    return jsonify({"error": "Order not found"}), 404

if __name__ == "__main__":
    app.run(port=5002, debug=True)
