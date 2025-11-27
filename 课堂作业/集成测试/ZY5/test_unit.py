import unittest
import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(__file__))

from app import InventoryService, OrderService, PaymentService

class TestInventoryService(unittest.TestCase):
    
    def setUp(self):
        """每个测试前重置库存"""
        from app import inventory
        inventory.clear()
        inventory.update({"book": 10, "pen": 5})
    
    def test_check_stock_success(self):
        """测试库存检查成功"""
        result = InventoryService.check_stock("book", 3)
        self.assertTrue(result["success"])
        self.assertEqual(result["stock"], 10)
    
    def test_check_stock_item_not_exist(self):
        """测试商品不存在"""
        result = InventoryService.check_stock("nonexistent", 1)
        self.assertFalse(result["success"])
        self.assertIn("不存在的商品", result["error"])
    
    def test_check_stock_insufficient(self):
        """测试库存不足"""
        result = InventoryService.check_stock("book", 15)
        self.assertFalse(result["success"])
        self.assertIn("库存不足", result["error"])
    
    def test_update_stock_success(self):
        """测试更新库存成功"""
        result = InventoryService.update_stock("book", 3)
        self.assertTrue(result["success"])
        self.assertEqual(result["remaining"], 7)
    
    def test_update_stock_item_not_exist(self):
        """测试更新不存在的商品库存"""
        result = InventoryService.update_stock("nonexistent", 1)
        self.assertFalse(result["success"])

class TestOrderService(unittest.TestCase):
    
    def setUp(self):
        """每个测试前重置数据"""
        from app import inventory, orders
        inventory.clear()
        inventory.update({"book": 10, "pen": 5})
        orders.clear()
    
    def test_create_order_success(self):
        """测试创建订单成功"""
        result = OrderService.create_order("book", 2)
        self.assertTrue(result["success"])
        self.assertEqual(result["order_id"], 1)
        self.assertEqual(result["remaining_stock"], 8)
    
    def test_create_order_insufficient_stock(self):
        """测试库存不足时创建订单"""
        result = OrderService.create_order("book", 15)
        self.assertFalse(result["success"])
        self.assertIn("库存不足", result["error"])
    
    def test_get_order(self):
        """测试获取订单信息"""
        # 先创建订单
        OrderService.create_order("book", 2)
        
        order = OrderService.get_order(1)
        self.assertIsNotNone(order)
        self.assertEqual(order["order_id"], 1)
        self.assertEqual(order["item"], "book")

class TestPaymentService(unittest.TestCase):
    
    def setUp(self):
        """每个测试前重置数据"""
        from app import inventory, orders, payment_records
        inventory.clear()
        inventory.update({"book": 10})
        orders.clear()
        payment_records.clear()
        
        # 创建一个测试订单
        OrderService.create_order("book", 2)
    
    def test_process_payment_success(self):
        """测试支付成功"""
        result = PaymentService.process_payment(1, 100)
        self.assertTrue(result["success"])
        self.assertEqual(result["payment_status"], "paid")
    
    def test_process_payment_order_not_exist(self):
        """测试支付不存在的订单"""
        result = PaymentService.process_payment(999, 100)
        self.assertFalse(result["success"])
        self.assertIn("订单不存在", result["error"])
    
    def test_process_payment_invalid_amount(self):
        """测试支付金额无效"""
        result = PaymentService.process_payment(1, 0)
        self.assertFalse(result["success"])
        self.assertIn("支付金额必须大于0", result["error"])

if __name__ == "__main__":
    # 运行单元测试
    unittest.main(verbosity=2)