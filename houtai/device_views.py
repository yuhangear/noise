from flask import Blueprint, request, jsonify
from sqlalchemy.exc import IntegrityError
from database import Database
from database import Device  # 假设 Device 模型在 models.py 文件中
import decimal 
from time_series_handler import start_reading
import asyncio
from threading import Thread

device_bp = Blueprint('device', __name__)
db = Database(user="root", password="123456", host="127.0.0.1", database="NoiseMonitoringSystem")

# 创建一个新的事件循环
loop = asyncio.new_event_loop()
# 在新线程中运行事件循环
def run_loop():
    asyncio.set_event_loop(loop)
    loop.run_forever()

# 启动事件循环线程
t = Thread(target=run_loop)
t.daemon = True
t.start()

@device_bp.route('/', methods=['POST'])
def device_operations():
    data = request.json
    action = data.get('action')

    if action == 'add':
        try:
            session = db.get_session()

            device_id = data.get('device_id')
            if device_id is not None:
                try:
                    device_id = int(device_id)
                except ValueError:
                    return jsonify({"code": -1, "message": "Invalid device_id, must be an integer"}), 400

            device_threshold = data.get('device_threshold')
            if device_threshold is not None:
                try:
                    device_threshold = decimal.Decimal(device_threshold)
                except decimal.InvalidOperation:
                    return jsonify({"code": -1, "message": "Invalid device_threshold, must be a valid decimal number"}), 400

            pump_id = data.get('pump_id')
            if pump_id is not None:
                try:
                    pump_id = int(pump_id)
                except ValueError:
                    return jsonify({"code": -1, "message": "Invalid pump_id, must be an integer"}), 400
                

            new_device = Device(
                device_name=data.get('device_name'),
                device_id = device_id ,
                device_type=data.get('device_type'),
                device_threshold=device_threshold,
                pump_id=pump_id,
                data_stream_url=data.get('data_stream_url'),
                send_type=data.get('send_type')
            )
            session.add(new_device)
            session.commit()
            session.close()
            return jsonify({"code": 0, "message": "Device added successfully"}), 201
        except IntegrityError:
            return jsonify({"code": -1, "message": "Failed to add device, check input data"}), 400

    elif action == 'delete':
        device_id = data.get('device_id')
        if not device_id:
            return jsonify({"code": -1, "message": "device_id is required"}), 400
        session = db.get_session()
        device = session.query(Device).filter_by(device_id=device_id).first()
        if device:
            session.delete(device)
            session.commit()
            session.close()
            return jsonify({"code": 0, "message": "Device deleted successfully"}), 200
        else:
            session.close()
            return jsonify({"code": -1, "message": "Device not found"}), 404

    elif action == 'update':
        device_id = data.get('device_id')
        if not device_id:
            return jsonify({"code": -1, "message": "device_id is required"}), 400
        session = db.get_session()
        device = session.query(Device).filter_by(device_id=device_id).first()
        if device:
            device.device_name = data.get('device_name', device.device_name)
            device.device_type = data.get('device_type', device.device_type)
            device.device_threshold = data.get('device_threshold', device.device_threshold)
            device.pump_id = data.get('pump_id', device.pump_id)
            device.data_stream_url = data.get('data_stream_url', device.data_stream_url)
            device.send_type = data.get('send_type', device.send_type)
            session.commit()
            session.close()
            return jsonify({"code": 0, "message": "Device updated successfully"}), 200
        else:
            session.close()
            return jsonify({"code": -1, "message": "Device not found"}), 404

    elif action == 'query':
        device_id = data.get('device_id')
        pump_id = data.get('pump_id')
        device_type = data.get('device_type')

        session = db.get_session()

        if device_id:
            device = session.query(Device).filter_by(device_id=device_id).first()
            if device:
                device_data = {
                    "device_id": device.device_id,
                    "device_name": device.device_name,
                    "device_type": device.device_type,
                    "device_threshold": float(device.device_threshold),
                    "pump_id": device.pump_id,
                    "data_stream_url": device.data_stream_url,
                    "send_type": device.send_type
                }
                session.close()
                return jsonify({"code": 0, "message": "Device queried successfully", "data": device_data}), 200
            else:
                session.close()
                return jsonify({"code": -1, "message": "Device not found"}), 404
        elif pump_id and device_type:
            devices = session.query(Device).filter_by(pump_id=pump_id, device_type=device_type).all()
        elif pump_id:
            devices = session.query(Device).filter_by(pump_id=pump_id).all()
        elif device_type:
            devices = session.query(Device).filter_by(device_type=device_type).all()
        else:
            devices = session.query(Device).all()

        device_list = []
        for device in devices:
            device_data = {
                "device_id": device.device_id,
                "device_name": device.device_name,
                "device_type": device.device_type,
                "device_threshold": float(device.device_threshold),
                "pump_id": device.pump_id,
                "data_stream_url": device.data_stream_url,
                "send_type": device.send_type
            }
            device_list.append(device_data)
        session.close()
        return jsonify({"code": 0, "message": "Devices queried successfully", "data": device_list}), 200

    elif action == 'read':

        data_stream_url = data.get('data_stream_url')
        device_id = data.get('device_id')
        if not data_stream_url:
            return jsonify({"code": -1, "message": "data_stream_url is required"}), 400
        
        try:
            # 在新的事件循环中运行异步函数
            asyncio.run_coroutine_threadsafe(start_reading(data_stream_url, device_id), loop)
            return jsonify({"code": 0, "message": "Started reading data from WebSocket"}), 200
        except Exception as e:
            return jsonify({"code": -1, "message": f"Error starting data reading: {str(e)}"}), 500


    else:
        return jsonify({"code": -1, "message": "Invalid action"}), 400