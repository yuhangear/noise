import asyncio
import websockets
import argparse


async def receive_data(uri):
    async with websockets.connect(uri) as websocket:
        while True:
            data = await websocket.recv()  # 接收数据
            print(f"Received: {data}")  # 打印接收到的数据


async def main():
    parser = argparse.ArgumentParser(description="WebSocket Client")
    parser.add_argument(
        '--port', type=int, default=6791, help="Port number to connect to the WebSocket server"
    )
    args = parser.parse_args()

    uri = f"ws://192.168.0.52:{args.port}"  # 动态设置 URI
    try:
        await receive_data(uri)
    except Exception as e:
        print(f"Error occurred: {e}")


if __name__ == "__main__":
    asyncio.run(main())
