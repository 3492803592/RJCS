# ecommerce_order.py
class ECommerceOrderSystem:
    def __init__(self):
        self.products = {
            "P001": {"name": "iPhone 15", "price": 5999, "stock": 10},
            "P002": {"name": "MacBook Pro", "price": 12999, "stock": 5},
            "P003": {"name": "AirPods", "price": 1299, "stock": 20}
        }
        self.orders = {}
        self.order_counter = 1
    
    def check_product_availability(self, product_id, quantity):
        """检查商品库存"""
        if product_id not in self.products:
            return False, "商品不存在"
        
        product = self.products[product_id]
        if product["stock"] < quantity:
            return False, f"库存不足，当前库存：{product['stock']}"
        
        return True, "库存充足"
    
    def calculate_total_price(self, product_id, quantity, coupon_code=None):
        """计算总价格"""
        if product_id not in self.products:
            return 0
        
        price = self.products[product_id]["price"] * quantity
        
        # 优惠券逻辑
        if coupon_code == "DISCOUNT10":
            price = price * 0.9
        elif coupon_code == "DISCOUNT20":
            price = price * 0.8
        
        return round(price, 2)
    
    def create_order(self, product_id, quantity, user_id, coupon_code=None):
        """创建订单"""
        # 检查库存
        available, message = self.check_product_availability(product_id, quantity)
        if not available:
            return False, message
        
        # 计算价格
        total_price = self.calculate_total_price(product_id, quantity, coupon_code)
        
        # 生成订单
        order_id = f"ORDER{self.order_counter:06d}"
        order = {
            "order_id": order_id,
            "user_id": user_id,
            "product_id": product_id,
            "quantity": quantity,
            "total_price": total_price,
            "status": "created",
            "coupon_code": coupon_code
        }
        
        # 更新库存
        self.products[product_id]["stock"] -= quantity
        
        # 保存订单
        self.orders[order_id] = order
        self.order_counter += 1
        
        return True, order
    
    def cancel_order(self, order_id):
        """取消订单"""
        if order_id not in self.orders:
            return False, "订单不存在"
        
        order = self.orders[order_id]
        if order["status"] == "cancelled":
            return False, "订单已取消"
        
        # 恢复库存
        product_id = order["product_id"]
        self.products[product_id]["stock"] += order["quantity"]
        
        # 更新订单状态
        order["status"] = "cancelled"
        
        return True, "订单取消成功"