import asyncio
import websockets

async def listen_ws(port):
    url = f"ws://127.0.0.1:{port}"
    try:
        async with websockets.connect(url) as websocket:
            print(f"成功连接到端口 {port}，正在等待数据...")
            while True:
                message = await websocket.recv()
                print(f"--- 收到数据 (Port {port}) ---")
                print(message)
    except Exception as e:
        print(f"连接端口 {port} 失败: {e}")

# 测试 12001 端口 (金色阳光麦克风)
if __name__ == "__main__":
    try:
        asyncio.run(listen_ws(12001))
    except KeyboardInterrupt:
        print("停止监测")
