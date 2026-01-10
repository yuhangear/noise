import asyncio
import json
import logging
from paho.mqtt import client as mqtt_client
from websockets.server import serve

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

DEVICE_CONFIG = [
    {"name": "金色阳光_麦克风_1", "id": "1", "topic": "noise_jinse_1", "ws_port": 12001},
    {"name": "金色阳光_振动_1", "id": "2", "topic": "zd_jinse_1", "ws_port": 12002},
    {"name": "中海国际_麦克风_1", "id": "3", "topic": "noise_zhonghai_1", "ws_port": 12003},
    {"name": "中海国际_麦克风_2", "id": "4", "topic": "noise_zhonghai_2", "ws_port": 12004},
    {"name": "中海国际_振动_1", "id": "5", "topic": "zd_zhonghai_1", "ws_port": 12005},
    {"name": "中海国际_振动_2", "id": "6", "topic": "zd_zhonghai_2", "ws_port": 12006},
]

CLIENTS = {cfg["ws_port"]: set() for cfg in DEVICE_CONFIG}
TOPIC_TO_PORT = {cfg["topic"]: cfg["ws_port"] for cfg in DEVICE_CONFIG}

async def socket_handler(websocket, port):
    CLIENTS[port].add(websocket)
    try:
        async for message in websocket:
            pass 
    except Exception:
        pass
    finally:
        CLIENTS[port].remove(websocket)

async def broadcast(port, message):
    if CLIENTS[port]:
        # 复制一份 set 以防在迭代时发生大小变化
        tasks = [asyncio.create_task(client.send(message)) for client in list(CLIENTS[port])]
        if tasks:
            await asyncio.wait(tasks)

def on_message(client, userdata, msg, loop):
    """注意：这里增加了 loop 参数"""
    try:
        topic = msg.topic
        payload = msg.payload.decode()
        if topic in TOPIC_TO_PORT:
            port = TOPIC_TO_PORT[topic]
            # 安全地在异步循环中调度任务
            asyncio.run_coroutine_threadsafe(broadcast(port, payload), loop)
    except Exception as e:
        logging.error(f"MQTT Error: {e}")

async def run_mqtt_ws_service():
    """这是供外部调用的核心函数"""
    loop = asyncio.get_running_loop()
    
    # 1. 启动 WebSocket
    for cfg in DEVICE_CONFIG:
        port = cfg["ws_port"]
        await serve(lambda ws, p=port: socket_handler(ws, p), "0.0.0.0", port)
        logging.info(f"WebSocket 监听端口: {port}")

    # 2. 配置 MQTT
    mqtt_broker = "127.0.0.1"
    client = mqtt_client.Client()
    # 使用 lambda 传入当前 loop
    client.on_message = lambda c, u, m: on_message(c, u, m, loop)
    
    try:
        client.connect(mqtt_broker, 1883)
        for cfg in DEVICE_CONFIG:
            client.subscribe(cfg["topic"])
        
        client.loop_start() # MQTT 库自带的后台线程循环
        
        while True:
            await asyncio.sleep(3600) # 保持协程活跃
            
    except Exception as e:
        logging.error(f"Service Error: {e}")