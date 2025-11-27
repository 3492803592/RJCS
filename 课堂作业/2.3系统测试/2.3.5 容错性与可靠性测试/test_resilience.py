import requests
import time

def test_reliability():
    print("=== 可靠性测试 ===")
    
    success_count = 0
    start_time = time.time()
    
    for i in range(20):
        r = requests.post("http://127.0.0.1:5000/payment", json={"amount": i * 10})
        
        if r.status_code == 200:
            success_count += 1
            print(f"请求 {i+1}: 成功")
        else:
            print(f"请求 {i+1}: 失败 - {r.status_code}")
        
        time.sleep(0.1)
    
    end_time = time.time()
    
    print(f"\n📊 测试结果:")
    print(f"总请求数: 20")
    print(f"成功: {success_count}")
    print(f"成功率: {success_count/20*100:.1f}%")
    print(f"总耗时: {end_time-start_time:.2f}秒")

if __name__ == '__main__':
    test_reliability()