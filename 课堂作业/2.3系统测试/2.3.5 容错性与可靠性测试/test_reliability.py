import requests
import time
import threading
from app import disconnect_db, reconnect_db

def test_payment_with_db_failure():
    print("=== 支付过程中的数据库故障测试 ===")
    
    # 测试正常支付
    print("1. 测试正常支付...")
    r1 = requests.post("http://127.0.0.1:5000/payment", json={"amount": 100})
    print(f"   正常支付: {r1.status_code}")
    
    # 在支付过程中断开数据库
    print("2. 模拟支付过程中数据库断开...")
    
    def break_db_during_payment():
        time.sleep(0.2)
        disconnect_db()
    
    breaker = threading.Thread(target=break_db_during_payment)
    breaker.start()
    
    r2 = requests.post("http://127.0.0.1:5000/payment", json={"amount": 200})
    print(f"   故障支付: {r2.status_code}")
    
    breaker.join()
    
    # 恢复数据库
    print("3. 恢复数据库连接...")
    reconnect_db()
    time.sleep(1)
    
    r3 = requests.post("http://127.0.0.1:5000/payment", json={"amount": 300})
    print(f"   恢复后支付: {r3.status_code}")
    
    # 检查结果
    if r1.status_code == 200 and r2.status_code == 500 and r3.status_code == 200:
        print("✅ 测试通过！")
    else:
        print(f"❌ 测试失败！状态码: {r1.status_code}, {r2.status_code}, {r3.status_code}")

if __name__ == '__main__':
    test_payment_with_db_failure()