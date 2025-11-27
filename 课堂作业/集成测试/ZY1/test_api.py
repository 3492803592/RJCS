import requests

BASE_URL = "http://127.0.0.1:5000"

def test_create_order():
    response = requests.post(f"{BASE_URL}/orders", json={"item": "Book", "quantity": 2})
    assert response.status_code == 201
    data = response.json()
    assert data["item"] == "Book"
    assert data["quantity"] == 2

def test_get_order():
    # 先创建一个订单
    create = requests.post(f"{BASE_URL}/orders", json={"item": "Pen", "quantity": 5})
    order_id = create.json()["id"]

    response = requests.get(f"{BASE_URL}/orders/{order_id}")
    assert response.status_code == 200
    assert response.json()["item"] == "Pen"

def test_update_order():
    create = requests.post(f"{BASE_URL}/orders", json={"item": "Notebook", "quantity": 1})
    order_id = create.json()["id"]

    response = requests.put(f"{BASE_URL}/orders/{order_id}", json={"quantity": 10})
    assert response.status_code == 200
    assert response.json()["quantity"] == 10

def test_delete_order():
    create = requests.post(f"{BASE_URL}/orders", json={"item": "Pencil", "quantity": 3})
    order_id = create.json()["id"]

    response = requests.delete(f"{BASE_URL}/orders/{order_id}")
    assert response.status_code == 200

    # 再次查询应返回404
    response = requests.get(f"{BASE_URL}/orders/{order_id}")
    assert response.status_code == 404
