from flask import Flask, request, jsonify

app = Flask(__name__)

# 模拟用户数据库（正常情况下应使用参数化查询）
users = {
    "admin": "123456",
    "test": "password"
}

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data.get("username", "")
    password = data.get("password", "")

    # 模拟 SQL 查询（这里用字典代替，避免真实数据库）
    if username in users and users[username] == password:
        return jsonify({"success": True}), 200
    else:
        return jsonify({"error": "Invalid username or password"}), 400

if __name__ == "__main__":
    app.run(debug=True)
