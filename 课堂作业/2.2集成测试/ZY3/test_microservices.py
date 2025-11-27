import pytest
import requests
import subprocess
import time
import os

USER_URL = "http://127.0.0.1:5001"
ORDER_URL = "http://127.0.0.1:5002"

@pytest.fixture(scope="session", autouse=True)
def start_services():
    # 启动两个微服务
    user_proc = subprocess.Popen(["python", "user_service.py"])
    order_proc = subprocess.Popen(["python", "order_service.py"])
    time.sleep(2)  # 等待服务启动
    yield
    user_proc.terminate()
    order_proc.terminate()

def test_create_user_and_order():
    # 先创建用户
    user_resp = requests.post(f"{USER_URL}/users", json={"name": "Alice"})
    assert user_resp.status_code == 201
    user_id = user_resp.json()["id"]

    # 再创建订单，依赖用户服务
    order_resp = requests.post(f"{ORDER_URL}/orders", json={"user_id": user_id, "item": "Book"})
    assert order_resp.status_code == 201
    order_data = order_resp.json()
    assert order_data["item"] == "Book"
    assert order_data["user_id"] == user_id

def test_invalid_user_order():
    # 尝试用不存在的用户创建订单
    order_resp = requests.post(f"{ORDER_URL}/orders", json={"user_id": "999", "item": "Pen"})
    assert order_resp.status_code == 400
    assert order_resp.json()["error"] == "Invalid user"
