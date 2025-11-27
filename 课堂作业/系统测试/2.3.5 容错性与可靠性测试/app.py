from flask import Flask, request, jsonify
import time

app = Flask(__name__)

# 模拟支付处理函数
def process_payment():
    # 模拟支付处理中的数据库操作
    time.sleep(0.5)  # 模拟数据库操作耗时
    if not app.db_connected:
        raise Exception("数据库连接在支付过程中断开!")
    return "支付成功"

@app.route('/payment', methods=['POST'])
def payment():
    data = request.get_json()
    amount = data.get('amount', 0)
    
    try:
        result = process_payment()
        return jsonify({"status": "success", "message": result}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

# 控制数据库连接状态
app.db_connected = True

def disconnect_db():
    app.db_connected = False
    print("🔴 数据库连接已断开")

def reconnect_db():
    app.db_connected = True  
    print("🟢 数据库连接已恢复")

if __name__ == '__main__':
    app.run(port=5000)