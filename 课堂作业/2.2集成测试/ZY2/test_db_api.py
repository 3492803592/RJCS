# test_db_api.py
import requests
import pytest
import os
import sqlite3
import subprocess
import time

BASE_URL = "http://127.0.0.1:5000"

@pytest.fixture(scope="session", autouse=True)
def start_server():
    # 确保数据库干净
    if os.path.exists("test.db"):
        os.remove("test.db")
    # 启动 Flask 服务
    proc = subprocess.Popen(["python", "app_db.py"])
    time.sleep(2)  # 等待服务启动
    yield
    proc.terminate()

def test_create_user():
    response = requests.post(f"{BASE_URL}/users", json={"name": "Alice", "age": 25})
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Alice"
    assert data["age"] == 25

def test_get_user():
    create = requests.post(f"{BASE_URL}/users", json={"name": "Bob", "age": 30})
    user_id = create.json()["id"]

    response = requests.get(f"{BASE_URL}/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Bob"

def test_update_user():
    create = requests.post(f"{BASE_URL}/users", json={"name": "Charlie", "age": 20})
    user_id = create.json()["id"]

    response = requests.put(f"{BASE_URL}/users/{user_id}", json={"name": "CharlieUpdated", "age": 21})
    assert response.status_code == 200
    assert response.json()["name"] == "CharlieUpdated"

def test_delete_user():
    create = requests.post(f"{BASE_URL}/users", json={"name": "David", "age": 40})
    user_id = create.json()["id"]

    response = requests.delete(f"{BASE_URL}/users/{user_id}")
    assert response.status_code == 200

    # 再次查询应返回404
    response = requests.get(f"{BASE_URL}/users/{user_id}")
    assert response.status_code == 404
