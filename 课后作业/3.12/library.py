class UserNotFoundError(Exception):
    pass

class BookNotFoundError(Exception):
    pass

class OutOfStockError(Exception):
    pass

# 模拟数据库
users = {"u1": {"name": "Alice"}, "u2": {"name": "Bob"}}
books = {"b1": {"title": "Python Basics", "stock": 2},
         "b2": {"title": "AI Testing", "stock": 0}}

def borrow_book(user: str, book: str) -> bool:
    # 1. 用户是否存在
    if user not in users:
        raise UserNotFoundError("用户不存在")

    # 2. 图书是否存在
    if book not in books:
        raise BookNotFoundError("图书不存在")

    # 3. 图书是否可借
    if books[book]["stock"] <= 0:
        raise OutOfStockError("库存为0，无法借书")

    # 借书成功，库存减少
    books[book]["stock"] -= 1
    return True
