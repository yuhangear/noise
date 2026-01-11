from flask import Blueprint, request, jsonify
from time_series_handler import query_data
from datetime import datetime, timedelta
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


def interpolate_24h_data(raw_data):
    """
    将原始数据插值为24个小时的数据点
    如果数据存在但没有24小时，进行插值，使其布满24小时
    返回24个数据点，每小时一个
    """
    if not raw_data:
        return []
    
    # 将时间字符串转换为datetime对象，并提取Leq值
    data_points = []
    for point in raw_data:
        try:
            # 解析时间字符串（InfluxDB返回的时间格式通常是 RFC3339）
            time_str = point.get('time', '')
            # 移除可能的时区信息，统一处理
            if 'T' in time_str:
                if time_str.endswith('Z'):
                    time_str = time_str[:-1]
                if '+' in time_str:
                    time_str = time_str.split('+')[0]
                try:
                    dt = datetime.fromisoformat(time_str.replace('Z', ''))
                except:
                    # 兼容不同的时间格式
                    dt = datetime.strptime(time_str.split('.')[0], '%Y-%m-%dT%H:%M:%S')
            else:
                dt = datetime.strptime(time_str, '%Y-%m-%d %H:%M:%S')
            
            leq_value = point.get('Leq')
            if leq_value is not None:
                data_points.append({
                    'time': dt,
                    'Leq': float(leq_value)
                })
        except Exception as e:
            print(f"⚠️ 解析数据点出错: {e}, 数据: {point}")
            continue
    
    if not data_points:
        return []
    
    # 按时间排序
    data_points.sort(key=lambda x: x['time'])
    
    # 获取当前时间作为结束时间
    end_time = datetime.utcnow()
    # 计算24小时前的时间
    start_time = end_time - timedelta(hours=24)
    
    # 生成24个小时的时间点（每小时一个）
    hourly_time_points = []
    for i in range(24):
        hour_time = start_time + timedelta(hours=i)
        hourly_time_points.append(hour_time)
    
    # 对每个小时时间点进行插值
    interpolated_data = []
    last_valid_value = None  # 用于forward fill
    
    for hour_time in hourly_time_points:
        # 找到该小时内最接近的数据点（前后30分钟内）
        search_start = hour_time - timedelta(minutes=30)
        search_end = hour_time + timedelta(minutes=30)
        
        candidates = []
        for point in data_points:
            if search_start <= point['time'] <= search_end:
                diff = abs((point['time'] - hour_time).total_seconds())
                candidates.append((diff, point))
        
        if candidates:
            # 选择最接近该小时的数据点
            candidates.sort(key=lambda x: x[0])
            best_point = candidates[0][1]
            leq_value = best_point['Leq']
            last_valid_value = leq_value
            interpolated_data.append({
                'time': hour_time.isoformat() + 'Z',
                'Leq': round(leq_value, 2)
            })
        else:
            # 如果没有找到该小时附近的数据，使用前一个有效值（forward fill）
            if last_valid_value is not None:
                interpolated_data.append({
                    'time': hour_time.isoformat() + 'Z',
                    'Leq': round(last_valid_value, 2)
                })
            else:
                # 如果还没有有效值，尝试找到该时间点之后最近的数据点
                future_point = None
                for point in data_points:
                    if point['time'] > hour_time:
                        future_point = point
                        break
                
                if future_point:
                    last_valid_value = future_point['Leq']
                    interpolated_data.append({
                        'time': hour_time.isoformat() + 'Z',
                        'Leq': round(last_valid_value, 2)
                    })
                else:
                    # 完全没有数据，使用0（这种情况不应该发生，因为我们已经查询到了数据）
                    interpolated_data.append({
                        'time': hour_time.isoformat() + 'Z',
                        'Leq': 0.0
                    })
    
    # 确保返回24个数据点
    if len(interpolated_data) < 24:
        # 如果数据点不足24个，用最后一个值填充
        if interpolated_data:
            last_value = interpolated_data[-1]['Leq']
            while len(interpolated_data) < 24:
                hour_time = hourly_time_points[len(interpolated_data)]
                interpolated_data.append({
                    'time': hour_time.isoformat() + 'Z',
                    'Leq': last_value
                })
    
    return interpolated_data[:24]  # 确保只返回24个


@influxdb_bp.route("/api/influxdb/query_24h", methods=["GET"])
def influxdb_query_24h():
    """
    查询过去24小时的数据，并进行插值处理
    返回24个数据点（每小时一个）
    """
    try:
        device_id = request.args.get('device_id')
        
        # 参数验证
        if not device_id:
            return jsonify({"code": -1, "message": "device_id is required"}), 400
        
        # 计算时间范围：当前时间往前24小时
        end_time = datetime.utcnow()
        start_time = end_time - timedelta(hours=24)
        
        # 格式化为 RFC3339 格式
        start_time_str = start_time.strftime('%Y-%m-%dT%H:%M:%SZ')
        end_time_str = end_time.strftime('%Y-%m-%dT%H:%M:%SZ')
        
        # 执行查询
        raw_data = query_data(device_id, start_time_str, end_time_str)
        
        if raw_data is None:
            raw_data = []
        
        # 如果查询到数据，进行插值处理
        if raw_data:
            interpolated_data = interpolate_24h_data(raw_data)
            return jsonify({
                "code": 0, 
                "message": "Query successful", 
                "data": interpolated_data
            }), 200
        else:
            # 没有查询到数据，返回空数组
            return jsonify({
                "code": 0, 
                "message": "No data found", 
                "data": []
            }), 200
    
    except Exception as e:
        print(f"❌ 24小时查询接口错误: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({"code": -1, "message": f"Query failed: {str(e)}"}), 500