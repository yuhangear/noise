from flask import Blueprint, request, jsonify
from time_series_handler import query_data
from datetime import datetime 
# 创建一个蓝图对象
influxdb_bp = Blueprint('influxdb', __name__)

@influxdb_bp.route("/api/influxdb/query", methods=["GET"])
def influxdb_query():
    try:
        device_id = request.args.get('device_id')
        start_time_str = request.args.get('start_time')
        end_time_str = request.args.get('end_time')

        # 参数验证
        if not device_id or not start_time_str or not end_time_str:
            return jsonify({"code": -1, "message": "device_id, start_time, and end_time are required"}), 400

        # 验证时间格式
        try:
            datetime.strptime(start_time_str, '%Y-%m-%dT%H:%M:%SZ')
            datetime.strptime(end_time_str, '%Y-%m-%dT%H:%M:%SZ')
        except ValueError:
            return jsonify({"code": -1, "message": "Invalid time format. Expected 'YYYY-MM-DDTHH:MM:SSZ'"}), 400

        # 执行查询
        data = query_data(device_id, start_time_str, end_time_str)
        
        if data is None:
            data = []
        
        return jsonify({"code": 0, "message": "Query successful", "data": data}), 200
    
    except Exception as e:
        print(f"❌ 查询接口错误: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({"code": -1, "message": f"Query failed: {str(e)}"}), 500