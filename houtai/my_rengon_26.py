import json
import time
import random
from datetime import datetime
from paho.mqtt import client as mqtt_client
from paho.mqtt.enums import CallbackAPIVersion

# --- 配置区 ---
MQTT_HOST = "127.0.0.1"
MQTT_PORT = 1883
# 与后台代码完全对应的设备列表
DEVICES = [
    {"name": "金色阳光_麦克风_1", "id": "1", "topic": "noise_jinse_1", "type": "noise"},
    {"name": "金色阳光_振动_1", "id": "2", "topic": "zd_jinse_1", "type": "vibration"},
    {"name": "中海国际_麦克风_1", "id": "3", "topic": "noise_zhonghai_1", "type": "noise"},
    {"name": "中海国际_麦克风_2", "id": "4", "topic": "noise_zhonghai_2", "type": "noise"},
    {"name": "中海国际_振动_1", "id": "5", "topic": "zd_zhonghai_1", "type": "vibration"},
    {"name": "中海国际_振动_2", "id": "6", "topic": "zd_zhonghai_2", "type": "vibration"},
]

def generate_noise_data(device_id):
    """生成噪声模拟数据"""
    return {
        "device_id": device_id,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "data": {
            "Leq": round(random.uniform(50, 70), 2),
            "Leq31": round(random.uniform(30, 40), 1),
            "Leq62": round(random.uniform(30, 45), 1),
            "Leq125": round(random.uniform(40, 50), 1),
            "Leq250": round(random.uniform(45, 55), 1),
            "Leq500": round(random.uniform(50, 60), 1),
            "Leq1000": round(random.uniform(50, 60), 1),
            "Leq2000": round(random.uniform(50, 60), 1),
            "Leq4000": round(random.uniform(45, 55), 1)
        }
    }

def generate_vibration_data(device_id):
    """生成振动模拟数据"""
    return {
        "device_id": device_id,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "data": {
            "Leq": round(random.uniform(55, 65), 2),
            "Leq20": round(random.uniform(30, 35), 1),
            "Leq50": round(random.uniform(30, 35), 1),
            "Leq200": round(random.uniform(40, 45), 1),
            "Leq500": round(random.uniform(45, 50), 1),
        }
    }

def run_sender():
    # 初始化 MQTT 客户端 (适配 Paho 2.x)
    client = mqtt_client.Client(CallbackAPIVersion.VERSION2)
    
    try:
        client.connect(MQTT_HOST, MQTT_PORT)
        print(f"成功连接到 MQTT Broker: {MQTT_HOST}")
        
        while True:
            for dev in DEVICES:
                # 根据类型生成数据
                if dev["type"] == "noise":
                    payload = generate_noise_data(dev["id"])
                else:
                    payload = generate_vibration_data(dev["id"])
                
                # 发布消息
                json_str = json.dumps(payload)
                client.publish(dev["topic"], json_str)
                print(f"已发送 [{dev['name']}] -> Topic: {dev['topic']}")
            
            print("-" * 30)
            time.sleep(2)  # 每 2 秒发送一轮数据
            
    except Exception as e:
        print(f"模拟器运行错误: {e}")
    finally:
        client.disconnect()

if __name__ == "__main__":
    run_sender()
