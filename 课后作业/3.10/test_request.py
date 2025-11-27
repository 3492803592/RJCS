import pytest
import requests
from requests.exceptions import Timeout

# 1. 测试成功请求分支
def test_get_success():
    response = requests.get("https://httpbin.org/get")
    assert response.status_code == 200
    assert "url" in response.json()

# 2. 测试错误请求分支（404）
def test_get_not_found():
    response = requests.get("https://httpbin.org/status/404")
    assert response.status_code == 404

# 3. 测试超时异常分支
def test_get_timeout():
    with pytest.raises(Timeout):
        requests.get("https://httpbin.org/delay/3", timeout=1)
