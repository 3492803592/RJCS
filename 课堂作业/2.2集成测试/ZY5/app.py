from flask import Flask, request, jsonify

app = Flask(__name__)

# 模拟数据存储
inventory = {"book": 10, "pen": 5, "laptop": 3}
orders = []
payment_records = []

# 1. 库存模块
class InventoryService:
    @staticmethod
    def check_stock(item, quantity):
        """检查库存"""
        if item not in inventory:
            return {"success": False, "error": "不存在的商品"}
        if inventory[item] < quantity:
            return {"success": False, "error": f"库存不足，当前库存: {inventory[item]}"}
        return {"success": True, "stock": inventory[item]}
    
    @staticmethod
    def update_stock(item, quantity):
        """更新库存"""
        if item in inventory:
            inventory[item] -= quantity
            return {"success": True, "remaining": inventory[item]}
        return {"success": False, "error": "商品不存在"}
    
    @staticmethod
    def get_inventory():
        """获取所有库存"""
        return inventory

# 2. 订单模块
class OrderService:
    @staticmethod
    def create_order(item, quantity):
        """创建订单"""
        # 检查库存
        stock_check = InventoryService.check_stock(item, quantity)
        if not stock_check["success"]:
            return stock_check
        
        # 扣减库存
        inventory_result = InventoryService.update_stock(item, quantity)
        if not inventory_result["success"]:
            return inventory_result
        
        # 生成订单
        order_id = len(orders) + 1
        order_data = {
            "order_id": order_id,
            "item": item,
            "quantity": quantity,
            "status": "created",
            "remaining_stock": inventory_result["remaining"]
        }
        orders.append(order_data)
        
        return {
            "success": True, 
            "order_id": order_id,
            "remaining_stock": inventory_result["remaining"]
        }
    
    @staticmethod
    def get_order(order_id):
        """获取订单信息"""
        if 1 <= order_id <= len(orders):
            return orders[order_id - 1]
        return None
    
    @staticmethod
    def get_all_orders():
        """获取所有订单"""
        return orders

# 3. 支付模块
class PaymentService:
    @staticmethod
    def process_payment(order_id, amount):
        """处理支付"""
        order = OrderService.get_order(order_id)
        if not order:
            return {"success": False, "error": "订单不存在"}
        
        if order["status"] == "paid":
            return {"success": False, "error": "订单已支付"}
        
        # 模拟支付逻辑
        if amount <= 0:
            return {"success": False, "error": "支付金额必须大于0"}
        
        # 记录支付
        payment_data = {
            "order_id": order_id,
            "amount": amount,
            "status": "paid"
        }
        payment_records.append(payment_data)
        
        # 更新订单状态
        order["status"] = "paid"
        order["paid_amount"] = amount
        
        return {"success": True, "payment_status": "paid", "order_id": order_id}

# RESTful API 接口
@app.route("/order", methods=["POST"])
def create_order_api():
    """下单接口"""
    data = request.json
    item = data.get("item")
    qty = data.get("qty", 1)
    
    if not item or qty <= 0:
        return jsonify({"error": "参数错误：商品名不能为空，数量必须大于0"}), 400
    
    result = OrderService.create_order(item, qty)
    if result["success"]:
        return jsonify(result)
    else:
        return jsonify({"error": result["error"]}), 400

@app.route("/payment", methods=["POST"])
def process_payment_api():
    """支付接口"""
    data = request.json
    order_id = data.get("order_id")
    amount = data.get("amount")
    
    if order_id is None or amount is None:
        return jsonify({"error": "缺少订单ID或金额"}), 400
    
    result = PaymentService.process_payment(order_id, amount)
    if result["success"]:
        return jsonify(result)
    else:
        return jsonify({"error": result["error"]}), 400

@app.route("/inventory", methods=["GET"])
def get_inventory_api():
    """查看库存接口"""
    return jsonify({"inventory": InventoryService.get_inventory()})

@app.route("/orders", methods=["GET"])
def get_orders_api():
    """查看所有订单"""
    return jsonify({"orders": OrderService.get_all_orders()})

@app.route("/payments", methods=["GET"])
def get_payments_api():
    """查看所有支付记录"""
    return jsonify({"payments": payment_records})

if __name__ == "__main__":
    app.run(debug=True, port=5000)