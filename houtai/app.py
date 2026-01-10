import jwt
import datetime
from flask import Flask, request, jsonify
from sqlalchemy.exc import IntegrityError
from database import Database, User  # 假设你的数据库类在 database.py 文件中
from flask_cors import CORS 
from user_views import user_bp
from pump_room_views import pump_room_bp 
from device_views import device_bp 
from history import influxdb_bp
from mqtt_ws_service import run_mqtt_ws_service
import asyncio
import threading
import logging
import os

app = Flask(__name__)
CORS(app)
db = Database(user="root", password="123456", host="127.0.0.1", database="NoiseMonitoringSystem")

SECRET_KEY = "123456"  # 生成 JWT 的密钥

def start_async_service():
    """在独立线程中启动 asyncio 事件循环"""
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(run_mqtt_ws_service())



def generate_token(user):
    """生成 JWT 令牌"""
    payload = {
        "user_id": user.user_id,
        "username": user.name,
        "role": user.role,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)  # 2 小时后过期
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")


@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")  # 假设你以后会有密码校验

    session = db.get_session()
    user = session.query(User).filter_by(name=username).first()
    session.close()

    if user:
        token = generate_token(user)
        return jsonify({
            "code": 0,
            "message": "Login successful",
            "data": {
                "userToken": token,
                "username": user.name
            }
        }), 200
    else:
        return jsonify({"code": -1, "message": "User not found"}), 401


# 注册用户蓝图
app.register_blueprint(user_bp, url_prefix='/api')
app.register_blueprint(pump_room_bp, url_prefix='/api/pump_rooms') 
app.register_blueprint(device_bp, url_prefix='/api/devices')
app.register_blueprint(influxdb_bp, url_prefix='/')
if __name__ == "__main__":

    mqtt_thread = threading.Thread(target=start_async_service)
    mqtt_thread.daemon = True
    mqtt_thread.start()

    # 禁用 use_reloader 避免线程被启动两次
    app.run(debug=True, host="0.0.0.0", port=5000, use_reloader=False)