# test_ecommerce_order.py
import unittest
from order import ECommerceOrderSystem

class TestECommerceOrderSystem(unittest.TestCase):
    
    def setUp(self):
        """测试前置设置"""
        self.system = ECommerceOrderSystem()
    
    def test_product_availability_success(self):
        """测试商品库存检查 - 成功情况"""
        result, message = self.system.check_product_availability("P001", 2)
        self.assertTrue(result)
        self.assertEqual(message, "库存充足")
    
    def test_product_availability_out_of_stock(self):
        """测试商品库存检查 - 库存不足"""
        result, message = self.system.check_product_availability("P001", 15)
        self.assertFalse(result)
        self.assertIn("库存不足", message)
    
    def test_product_availability_nonexistent(self):
        """测试商品库存检查 - 商品不存在"""
        result, message = self.system.check_product_availability("P999", 1)
        self.assertFalse(result)
        self.assertEqual(message, "商品不存在")
    
    def test_calculate_price_without_coupon(self):
        """测试价格计算 - 无优惠券"""
        price = self.system.calculate_total_price("P001", 2)
        expected_price = 5999 * 2
        self.assertEqual(price, expected_price)
    
    def test_calculate_price_with_coupon(self):
        """测试价格计算 - 使用优惠券"""
        price = self.system.calculate_total_price("P001", 1, "DISCOUNT10")
        expected_price = 5999 * 0.9
        self.assertEqual(price, expected_price)
    
    def test_create_order_success(self):
        """测试创建订单 - 成功情况"""
        initial_stock = self.system.products["P001"]["stock"]
        
        success, result = self.system.create_order("P001", 2, "USER001")
        
        self.assertTrue(success)
        self.assertEqual(result["user_id"], "USER001")
        self.assertEqual(result["quantity"], 2)
        self.assertEqual(result["status"], "created")
        
        # 验证库存减少
        self.assertEqual(self.system.products["P001"]["stock"], initial_stock - 2)
    
    def test_create_order_insufficient_stock(self):
        """测试创建订单 - 库存不足"""
        success, message = self.system.create_order("P001", 50, "USER001")
        
        self.assertFalse(success)
        self.assertIn("库存不足", message)
    
    def test_create_order_nonexistent_product(self):
        """测试创建订单 - 商品不存在"""
        success, message = self.system.create_order("P999", 1, "USER001")
        
        self.assertFalse(success)
        self.assertEqual(message, "商品不存在")
    
    def test_cancel_order_success(self):
        """测试取消订单 - 成功情况"""
        # 先创建订单
        success, order = self.system.create_order("P001", 2, "USER001")
        order_id = order["order_id"]
        initial_stock = self.system.products["P001"]["stock"]
        
        # 取消订单
        success, message = self.system.cancel_order(order_id)
        
        self.assertTrue(success)
        self.assertEqual(message, "订单取消成功")
        
        # 验证库存恢复
        self.assertEqual(self.system.products["P001"]["stock"], initial_stock + 2)
        
        # 验证订单状态
        self.assertEqual(self.system.orders[order_id]["status"], "cancelled")
    
    def test_cancel_order_nonexistent(self):
        """测试取消订单 - 订单不存在"""
        success, message = self.system.cancel_order("ORDER999999")
        
        self.assertFalse(success)
        self.assertEqual(message, "订单不存在")
    
    def test_cancel_order_already_cancelled(self):
        """测试取消订单 - 重复取消"""
        # 创建并取消订单
        success, order = self.system.create_order("P001", 1, "USER001")
        self.system.cancel_order(order["order_id"])
        
        # 再次取消
        success, message = self.system.cancel_order(order["order_id"])
        
        self.assertFalse(success)
        self.assertEqual(message, "订单已取消")
    
    def test_boundary_conditions(self):
        """测试边界条件"""
        # 测试刚好等于库存的数量
        success, result = self.system.create_order("P002", 5, "USER001")
        self.assertTrue(success)
        
        # 测试超过库存1个
        success, message = self.system.create_order("P003", 21, "USER001")
        self.assertFalse(success)
    
    def test_multiple_orders_same_product(self):
        """测试同一商品多次下单"""
        # 第一次下单
        success1, order1 = self.system.create_order("P001", 3, "USER001")
        self.assertTrue(success1)
        
        # 第二次下单
        success2, order2 = self.system.create_order("P001", 5, "USER002")
        self.assertTrue(success2)
        
        # 验证库存正确减少
        self.assertEqual(self.system.products["P001"]["stock"], 2)
    
    def test_order_id_generation(self):
        """测试订单ID生成序列"""
        success1, order1 = self.system.create_order("P001", 1, "USER001")
        success2, order2 = self.system.create_order("P002", 1, "USER002")
        
        self.assertEqual(order1["order_id"], "ORDER000001")
        self.assertEqual(order2["order_id"], "ORDER000002")

def run_tests():
    """运行测试套件"""
    test_suite = unittest.TestLoader().loadTestsFromTestCase(TestECommerceOrderSystem)
    test_runner = unittest.TextTestRunner(verbosity=2)
    result = test_runner.run(test_suite)
    return result

if __name__ == "__main__":
    run_tests()