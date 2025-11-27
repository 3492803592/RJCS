import pytest
from unittest.mock import MagicMock
from bank import transfer

def test_transfer_normal():
    """跨用户正常转账"""
    a = {"balance": 100}
    b = {"balance": 50}
    assert transfer(a, b, 30) is True
    assert a["balance"] == 70
    assert b["balance"] == 80

def test_transfer_negative():
    """负数金额"""
    a, b = {"balance": 100}, {"balance": 50}
    with pytest.raises(ValueError, match="转账金额必须为正数"):
        transfer(a, b, -10)

def test_transfer_insufficient_balance():
    """余额不足"""
    a, b = {"balance": 20}, {"balance": 50}
    with pytest.raises(ValueError, match="余额不足"):
        transfer(a, b, 50)

def test_transfer_with_mock():
    """使用 unittest.mock 验证边界条件"""
    mock_accountA = MagicMock()
    mock_accountB = MagicMock()
    mock_accountA.__getitem__.side_effect = {"balance": 100}.__getitem__
    mock_accountB.__getitem__.side_effect = {"balance": 50}.__getitem__

    # 模拟余额不足
    with pytest.raises(ValueError):
        transfer({"balance": 10}, {"balance": 50}, 20)
