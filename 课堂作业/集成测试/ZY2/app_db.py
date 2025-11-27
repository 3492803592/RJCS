# app_db.py
import sqlite3
from flask import Flask, request, jsonify, g

app = Flask(__name__)
DATABASE = "test.db"

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(exception):
    db = g.pop("db", None)
    if db is not None:
        db.close()

def init_db():
    db = get_db()
    db.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, age INTEGER)")
    db.commit()

@app.route("/users", methods=["POST"])
def create_user():
    data = request.json
    db = get_db()
    cursor = db.execute("INSERT INTO users (name, age) VALUES (?, ?)", (data["name"], data["age"]))
    db.commit()
    user_id = cursor.lastrowid
    return jsonify({"id": user_id, "name": data["name"], "age": data["age"]}), 201

@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    db = get_db()
    user = db.execute("SELECT * FROM users WHERE id=?", (user_id,)).fetchone()
    if user:
        return jsonify(dict(user)), 200
    return jsonify({"error": "User not found"}), 404

@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    data = request.json
    db = get_db()
    db.execute("UPDATE users SET name=?, age=? WHERE id=?", (data["name"], data["age"], user_id))
    db.commit()
    return jsonify({"id": user_id, "name": data["name"], "age": data["age"]}), 200

@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    db = get_db()
    db.execute("DELETE FROM users WHERE id=?", (user_id,))
    db.commit()
    return jsonify({"message": "User deleted"}), 200

if __name__ == "__main__":
    with app.app_context():
        init_db()
    app.run(debug=True)
