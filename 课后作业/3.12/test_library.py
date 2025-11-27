import pytest
from library import borrow_book, users, books, UserNotFoundError, BookNotFoundError, OutOfStockError

def test_borrow_success():
    # 正常借书
    books["b1"]["stock"] = 2
    assert borrow_book("u1", "b1") is True
    assert books["b1"]["stock"] == 1

def test_user_not_found():
    # 用户不存在
    with pytest.raises(UserNotFoundError):
        borrow_book("u999", "b1")

def test_book_not_found():
    # 图书不存在
    with pytest.raises(BookNotFoundError):
        borrow_book("u1", "b999")

def test_out_of_stock():
    # 图书库存为0
    books["b2"]["stock"] = 0
    with pytest.raises(OutOfStockError):
        borrow_book("u1", "b2")

def test_stock_decreases():
    # 借书后库存减少
    books["b1"]["stock"] = 1
    borrow_book("u2", "b1")
    assert books["b1"]["stock"] == 0
