import requests

def test_sql_injection():
    url = "http://127.0.0.1:5000/login"
    payload = {"username": "' OR 1=1 --", "password": "xxx"}
    res = requests.post(url, json=payload)

    # 预期：接口应该拒绝请求，而不是登录成功
    assert res.status_code == 400 or "error" in res.text.lower()
    print("SQL 注入测试结果:", res.status_code, res.text)

if __name__ == "__main__":
    test_sql_injection()
