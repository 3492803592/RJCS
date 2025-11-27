from flask import Flask, request, jsonify, render_template_string
import sqlite3
import time
import random

app = Flask(__name__)

# 简单的内存数据库初始化
def init_db():
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    # 插入测试数据
    for i in range(100):
        cursor.execute(
            "INSERT INTO users (username, email) VALUES (?, ?)",
            (f"user{i}", f"user{i}@test.com")
        )
    conn.commit()
    return conn

# 全局数据库连接
db_connection = init_db()

# HTML模板
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>用户管理系统</title>
</head>
<body>
    <h1>用户管理</h1>
    <form action="/add_user" method="post">
        <input type="text" name="username" placeholder="用户名" required>
        <input type="email" name="email" placeholder="邮箱" required>
        <button type="submit">添加用户</button>
    </form>
    
    <h2>用户列表</h2>
    <ul>
        {% for user in users %}
        <li>{{ user[1] }} - {{ user[2] }}</li>
        {% endfor %}
    </ul>
    
    <form action="/search" method="get">
        <input type="text" name="query" placeholder="搜索用户">
        <button type="submit">搜索</button>
    </form>
</body>
</html>
'''

@app.route('/')
def index():
    """首页 - 显示所有用户"""
    cursor = db_connection.cursor()
    cursor.execute("SELECT * FROM users LIMIT 50")
    users = cursor.fetchall()
    return render_template_string(HTML_TEMPLATE, users=users)

@app.route('/add_user', methods=['POST'])
def add_user():
    """添加用户"""
    username = request.form.get('username')
    email = request.form.get('email')
    
    if not username or not email:
        return "用户名和邮箱不能为空", 400
    
    try:
        cursor = db_connection.cursor()
        cursor.execute(
            "INSERT INTO users (username, email) VALUES (?, ?)",
            (username, email)
        )
        db_connection.commit()
        return "用户添加成功", 201
    except sqlite3.IntegrityError:
        return "用户名已存在", 400

@app.route('/search')
def search_users():
    """搜索用户 - 存在SQL注入漏洞"""
    query = request.args.get('query', '')
    
    cursor = db_connection.cursor()
    # 故意制造SQL注入漏洞
    sql = f"SELECT * FROM users WHERE username LIKE '%{query}%' OR email LIKE '%{query}%'"
    cursor.execute(sql)
    users = cursor.fetchall()
    
    return jsonify([dict(id=user[0], username=user[1], email=user[2]) for user in users])

@app.route('/api/users')
def get_users_api():
    """API接口 - 获取用户列表"""
    cursor = db_connection.cursor()
    cursor.execute("SELECT * FROM users LIMIT 100")
    users = cursor.fetchall()
    
    # 模拟处理时间
    time.sleep(0.1)
    
    return jsonify([dict(id=user[0], username=user[1], email=user[2]) for user in users])

@app.route('/slow')
def slow_endpoint():
    """模拟慢接口"""
    delay = random.uniform(1, 3)
    time.sleep(delay)
    return f"延迟响应: {delay:.2f}秒"

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)