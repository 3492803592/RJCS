import requests, multiprocessing, time
import pytest
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from app.checkout_service import app

def run_server():
    app.run(port=5000, debug=False, use_reloader=False)

@pytest.fixture(scope="function")
def server():
    p = multiprocessing.Process(target=run_server)
    p.start()
    time.sleep(1)  # 等待服务启动
    yield
    p.terminate()
    p.join()

def test_checkout_total(server):
    """TC01: 正常购物车计算"""
    data = {"items": [{"price": 20, "quantity": 3}]}
    res = requests.post("http://127.0.0.1:5000/checkout", json=data)
    assert res.status_code == 200
    assert res.json()["total"] == 60

def test_empty_cart(server):
    """TC02: 空购物车"""
    data = {"items": []}
    res = requests.post("http://127.0.0.1:5000/checkout", json=data)
    assert res.status_code == 400
    assert res.json()["error"] == "empty cart"

def test_missing_items_field(server):
    """TC03: 缺少 items 字段"""
    res = requests.post("http://127.0.0.1:5000/checkout", json={})
    assert res.status_code == 400

def test_multiple_items(server):
    """TC04: 多商品计算"""
    data = {"items": [
        {"price": 10, "quantity": 2},
        {"price": 5, "quantity": 4}
    ]}
    res = requests.post("http://127.0.0.1:5000/checkout", json=data)
    assert res.status_code == 200
    assert res.json()["total"] == 10*2 + 5*4

def test_invalid_data_type(server):
    """TC05: 非法数据类型"""
    data = {"items": [{"price": "abc", "quantity": 2}]}
    res = requests.post("http://127.0.0.1:5000/checkout", json=data)
    assert res.status_code == 400

def test_concurrent_requests(server):
    """TC06: 并发请求"""
    data = {"items": [{"price": 1, "quantity": 1}]}
    results = []

    def send_request():
        res = requests.post("http://127.0.0.1:5000/checkout", json=data)
        results.append(res.status_code)

    import threading
    threads = [threading.Thread(target=send_request) for _ in range(20)]
    for t in threads: t.start()
    for t in threads: t.join()

    assert all(code == 200 for code in results)
