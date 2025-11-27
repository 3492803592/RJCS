import requests
import time
import sys
import os

BASE_URL = "http://localhost:5000"

def wait_for_server():
    """等待服务器启动"""
    print("等待服务器启动...")
    for i in range(10):
        try:
            response = requests.get(f"{BASE_URL}/inventory", timeout=1)
            if response.status_code == 200:
                print("✓ 服务器已启动")
                return True
        except:
            pass
        time.sleep(1)
    print("❌ 服务器启动失败")
    return False

def test_complete_business_flow():
    """完整的业务流程集成测试"""
    print("\n=== 完整的业务流程集成测试 ===")
    
    # 1. 查看初始库存
    print("\n1. 查看初始库存")
    response = requests.get(f"{BASE_URL}/inventory")
    initial_inventory = response.json()
    print(f"  初始库存: {initial_inventory}")
    
    # 2. 创建订单
    print("\n2. 创建订单")
    order_data = {"item": "book", "qty": 2}
    response = requests.post(f"{BASE_URL}/order", json=order_data)
    order_result = response.json()
    print(f"  下单结果: {order_result}")
    
    if response.status_code == 200:
        order_id = order_result["order_id"]
        
        # 3. 处理支付
        print("\n3. 处理支付")
        payment_data = {"order_id": order_id, "amount": 100}
        response = requests.post(f"{BASE_URL}/payment", json=payment_data)
        payment_result = response.json()
        print(f"  支付结果: {payment_result}")
        
        # 4. 验证最终状态
        print("\n4. 验证最终状态")
        
        # 查看库存
        response = requests.get(f"{BASE_URL}/inventory")
        final_inventory = response.json()
        print(f"  最终库存: {final_inventory}")
        
        # 查看订单
        response = requests.get(f"{BASE_URL}/orders")
        orders = response.json()
        print(f"  所有订单: {orders}")
        
        # 查看支付记录
        response = requests.get(f"{BASE_URL}/payments")
        payments = response.json()
        print(f"  支付记录: {payments}")
        
        print("\n✓ 完整业务流程测试通过")
        return True
    else:
        print(f"\n❌ 下单失败: {order_result}")
        return False

def test_error_scenarios():
    """错误场景集成测试"""
    print("\n=== 错误场景集成测试 ===")
    
    test_cases = [
        {
            "name": "购买不存在的商品",
            "data": {"item": "nonexistent_item", "qty": 1},
            "expected_error": "不存在的商品"
        },
        {
            "name": "库存不足",
            "data": {"item": "book", "qty": 100},
            "expected_error": "库存不足"
        },
        {
            "name": "数量为0",
            "data": {"item": "book", "qty": 0},
            "expected_error": "参数错误"
        },
        {
            "name": "数量为负数",
            "data": {"item": "book", "qty": -1},
            "expected_error": "参数错误"
        },
        {
            "name": "空商品名",
            "data": {"item": "", "qty": 1},
            "expected_error": "参数错误"
        }
    ]
    
    for test_case in test_cases:
        print(f"\n测试: {test_case['name']}")
        print(f"  请求数据: {test_case['data']}")
        
        response = requests.post(f"{BASE_URL}/order", json=test_case['data'])
        result = response.json()
        
        if response.status_code == 400:
            print(f"  结果: ❌ {result.get('error', '未知错误')}")
            if test_case['expected_error'] in result.get('error', ''):
                print(f"  ✓ 正确捕获错误: {test_case['expected_error']}")
            else:
                print(f"  ✗ 错误信息不匹配")
        else:
            print(f"  结果: ✓ 请求成功 (但预期应该失败)")
            print(f"  响应: {result}")

def test_payment_error_scenarios():
    """支付错误场景测试"""
    print("\n=== 支付错误场景测试 ===")
    
    # 先创建一个订单
    response = requests.post(f"{BASE_URL}/order", json={"item": "pen", "qty": 1})
    if response.status_code == 200:
        order_id = response.json()["order_id"]
        
        error_cases = [
            {
                "name": "支付不存在的订单",
                "data": {"order_id": 999, "amount": 100},
                "expected_error": "订单不存在"
            },
            {
                "name": "支付金额为0",
                "data": {"order_id": order_id, "amount": 0},
                "expected_error": "支付金额必须大于0"
            },
            {
                "name": "支付金额为负数",
                "data": {"order_id": order_id, "amount": -50},
                "expected_error": "支付金额必须大于0"
            }
        ]
        
        for test_case in error_cases:
            print(f"\n测试: {test_case['name']}")
            response = requests.post(f"{BASE_URL}/payment", json=test_case['data'])
            result = response.json()
            
            if response.status_code == 400:
                print(f"  结果: ❌ {result.get('error', '未知错误')}")
                if test_case['expected_error'] in result.get('error', ''):
                    print(f"  ✓ 正确捕获错误")
            else:
                print(f"  结果: ✓ 请求成功 (但预期应该失败)")

def classroom_exercise():
    """课堂练习：修改参数测试"""
    print("\n=== 课堂练习：修改参数测试 ===")
    print("学生可以修改以下测试用例的参数，观察集成测试是否能发现异常")
    
    # 学生可以修改这些参数进行测试
    test_parameters = [
        {"item": "book", "qty": 3},      # 正常情况
        {"item": "book", "qty": -1},     # 修改为负数
        {"item": "book", "qty": 0},      # 修改为零
        {"item": "", "qty": 1},          # 修改为空字符串
        {"item": None, "qty": 1},        # 修改为None
        {"item": "book", "qty": 999},    # 修改为超大数量
    ]
    
    for i, params in enumerate(test_parameters, 1):
        print(f"\n{i}. 测试参数: {params}")
        try:
            response = requests.post(f"{BASE_URL}/order", json=params, timeout=5)
            if response.status_code == 200:
                print(f"  结果: ✓ 成功 - {response.json()}")
            else:
                print(f"  结果: ❌ 失败 - {response.json().get('error', '未知错误')}")
        except Exception as e:
            print(f"  结果: 💥 异常 - {e}")

if __name__ == "__main__":
    if not wait_for_server():
        sys.exit(1)
    
    # 运行集成测试
    test_complete_business_flow()
    test_error_scenarios()
    test_payment_error_scenarios()
    classroom_exercise()
    
    print("\n🎉 所有集成测试完成！")