import asyncio
import websockets
import json
from influxdb import InfluxDBClient
from influxdb.exceptions import InfluxDBClientError, InfluxDBServerError
from datetime import datetime 

# ===================== 修复核心：初始化InfluxDB（自动创建数据库） =====================
def init_influxdb():
    """初始化InfluxDB连接，自动创建不存在的数据库"""
    # 先创建无数据库的客户端（用于创建数据库）
    client = InfluxDBClient(
        host='127.0.0.1', 
        port=8086, 
        username='my_user', 
        password='123456'
    )
    
    # 检查并创建数据库
    db_name = 'my_database'
    try:
        # 获取现有数据库列表
        databases = client.get_list_database()
        db_names = [db['name'] for db in databases]
        
        if db_name not in db_names:
            client.create_database(db_name)
            print(f"✅ 数据库 {db_name} 创建成功")
        else:
            print(f"✅ 数据库 {db_name} 已存在")
        
        # 切换到目标数据库
        client.switch_database(db_name)
        return client
    except (InfluxDBClientError, InfluxDBServerError) as e:
        print(f"❌ InfluxDB初始化失败: {e}")
        exit(1)  # 初始化失败则退出程序
    except Exception as e:
        print(f"❌ 未知错误: {e}")
        exit(1)

# 初始化InfluxDB客户端（修复核心）
client = init_influxdb()

async def process_message(message, device_id):
    try:
        data = json.loads(message)
        time_str = data.get('time')
        data_fields = data.get('data')

        if time_str and data_fields:
            # 将时间字符串转换为 RFC3339 格式
            dt = datetime.strptime(time_str, '%Y-%m-%d %H:%M:%S')
            rfc3339_time = dt.isoformat() + 'Z'

            flattened_fields = {}
            for key, value in data_fields.items():
                if isinstance(value, dict):
                    for sub_key, sub_value in value.items():
                        # 确保字段值是数值类型（InfluxDB要求fields必须是数值）
                        if isinstance(sub_value, (int, float)):
                            flattened_fields[f"{key}_{sub_key}"] = sub_value
                        else:
                            print(f"⚠️ 字段 {key}_{sub_key} 值 {sub_value} 非数值，跳过")
                elif isinstance(value, (int, float)):
                    flattened_fields[key] = value
                else:
                    print(f"⚠️ 字段 {key} 值 {value} 非数值，跳过")

            if not flattened_fields:
                print("⚠️ 无有效数值字段，跳过写入")
                return

            json_body = [
                {
                    "measurement": "device_data",
                    "tags": {
                        "device_id": str(device_id)  # 统一转为字符串，避免类型问题
                    },
                    "time": rfc3339_time,
                    "fields": flattened_fields
                }
            ]
            
            # 写入数据时增加异常捕获
            result = client.write_points(json_body)
            if result:
                print(f"✅ 设备 {device_id} 数据写入成功")
            else:
                print(f"❌ 设备 {device_id} 数据写入失败（无返回结果）")
        else:
            print(f"⚠️ 设备 {device_id} 数据缺少 'time' 或 'data' 字段")  
    except json.JSONDecodeError:
        print(f"❌ 设备 {device_id} 消息不是合法JSON: {message[:50]}...")
    except ValueError as e:
        print(f"❌ 设备 {device_id} 时间格式错误: {e} (要求格式：%Y-%m-%d %H:%M:%S)")
    except (InfluxDBClientError, InfluxDBServerError) as e:
        print(f"❌ 设备 {device_id} InfluxDB写入错误: {e}")
    except Exception as e:
        print(f"❌ 设备 {device_id} 处理消息异常: {e}")

async def start_reading(url, device_id):
    """ 连接 WebSocket 并持续监听消息（优化重连机制） """
    retry_count = 0
    max_retry = 10  # 限制最大重试次数（可选）
    while retry_count < max_retry:
        try:
            async with websockets.connect(url) as ws:
                print(f"🔗 设备 {device_id} WebSocket已连接: {url}")
                retry_count = 0  # 连接成功重置重试计数

                async for message in ws:
                    await process_message(message, device_id)

        except websockets.exceptions.ConnectionClosed:
            print(f"⚠️ 设备 {device_id} WebSocket连接被关闭，重试中...")
        except Exception as e:
            retry_count += 1
            print(f"❌ 设备 {device_id} WebSocket错误: {e}，{5*retry_count}秒后重试（第{retry_count}/{max_retry}次）")
            await asyncio.sleep(5 * retry_count)  # 指数退避重连
    print(f"❌ 设备 {device_id} WebSocket重试{max_retry}次失败，停止重试")


def query_data(device_id, start_time, end_time):
    """ 依据 device_id 和时间范围查询数据（修复InfluxDB查询语法） """
    # InfluxDB 查询语法：tag 查询使用 = 符号，字符串值使用单引号
    device_id_str = str(device_id)
    
    # 尝试多种查询语法以兼容不同版本的 InfluxDB
    # 方法1: 不使用引号（最常用）
    query = f"SELECT * FROM device_data WHERE device_id = '{device_id_str}' AND time >= '{start_time}' AND time <= '{end_time}' ORDER BY time ASC"
    
    print(f"🔍 执行查询: device_id={device_id_str}, start_time={start_time}, end_time={end_time}")
    print(f"📝 查询语句: {query}")
    
    try:
        result = client.query(query)
        # InfluxDB 返回的是 ResultSet 对象，使用 get_points() 方法获取数据点
        points = list(result.get_points())
        
        # 格式化返回数据，确保字段名正确
        formatted_points = []
        for point in points:
            formatted_point = {
                "time": point.get("time", ""),
                "device_id": point.get("device_id", device_id_str)
            }
            # 添加所有数值字段（包括扁平化后的 data_ 前缀字段）
            for key, value in point.items():
                if key not in ["time", "device_id"] and value is not None:
                    formatted_point[key] = value
            formatted_points.append(formatted_point)
        
        print(f"✅ 查询到 {len(formatted_points)} 条数据")
        if len(formatted_points) > 0:
            print(f"📊 第一条数据示例字段: {list(formatted_points[0].keys())}")
            # 只打印前几个字段的值，避免输出过长
            sample_data = {k: v for k, v in list(formatted_points[0].items())[:5]}
            print(f"📊 第一条数据示例值: {sample_data}")
        return formatted_points
    except (InfluxDBClientError, InfluxDBServerError) as e:
        print(f"❌ InfluxDB查询错误: {e}")
        print(f"查询语句: {query}")
        # 尝试使用双引号的语法
        try:
            print("🔄 尝试使用双引号语法...")
            query2 = f'SELECT * FROM "device_data" WHERE "device_id" = \'{device_id_str}\' AND time >= \'{start_time}\' AND time <= \'{end_time}\' ORDER BY time ASC'
            result2 = client.query(query2)
            points2 = list(result2.get_points())
            formatted_points2 = []
            for point in points2:
                formatted_point = {
                    "time": point.get("time", ""),
                    "device_id": point.get("device_id", device_id_str)
                }
                for key, value in point.items():
                    if key not in ["time", "device_id"] and value is not None:
                        formatted_point[key] = value
                formatted_points2.append(formatted_point)
            print(f"✅ 使用双引号语法查询到 {len(formatted_points2)} 条数据")
            return formatted_points2
        except Exception as e2:
            print(f"❌ 双引号语法也失败: {e2}")
            import traceback
            traceback.print_exc()
            return []
    except Exception as e:
        print(f"❌ 未知查询错误: {e}")
        print(f"查询语句: {query}")
        import traceback
        traceback.print_exc()
        return []
    
if __name__ == "__main__":
    # 替换为你的实际WebSocket地址
    url = "ws://example.com/socket"  
    # 设备ID（建议用字符串，避免InfluxDB标签类型问题）
    device_id = "123"  

    # 运行WebSocket监听
    asyncio.run(start_reading(url, device_id))