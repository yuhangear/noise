from flask import Blueprint, request, jsonify
from sqlalchemy.exc import IntegrityError
from database import Database, PumpRoom

pump_room_bp = Blueprint("pump_room", __name__, url_prefix="/api/pump_rooms")

db = Database(user="root", password="123456", host="127.0.0.1", database="NoiseMonitoringSystem")


@pump_room_bp.route("/", methods=["POST"])
def pump_room_operations():
    """泵房管理统一接口"""
    data = request.json
    action = data.get("action")

    session = db.get_session()

    try:
        if action == "create":
            new_pump = PumpRoom(
                community_name=data.get("community_name"),
                location=data.get("location"),
                latitude=data.get("latitude"),
                longitude=data.get("longitude"),
                soundproof_cover_count=data.get("soundproof_cover_count"),
                water_supply_type=data.get("water_supply_type"),
                pump_unit_count=data.get("pump_unit_count"),
                pump_rated_power=data.get("pump_rated_power"),
                total_devices=data.get("total_devices"),
                online_devices=data.get("online_devices"),
            )
            db.add_data(new_pump)
            return jsonify({"code": 0, "message": "泵房信息添加成功"}), 201

        elif action == "get_all":
            pump_rooms = session.query(PumpRoom).all()
            return jsonify({
                "code": 0,
                "data": [
                    {
                        "pump_id": p.pump_id,
                        "community_name": p.community_name,
                        "location": p.location,
                        "latitude": float(p.latitude),
                        "longitude": float(p.longitude),
                        "soundproof_cover_count": p.soundproof_cover_count,
                        "water_supply_type": p.water_supply_type,
                        "pump_unit_count": p.pump_unit_count,
                        "pump_rated_power": float(p.pump_rated_power),
                        "total_devices": p.total_devices,
                        "online_devices": p.online_devices,
                    }
                    for p in pump_rooms
                ]
            }), 200

        elif action == "get_one":
            pump_id = data.get("pump_id")
            pump = session.query(PumpRoom).filter_by(pump_id=pump_id).first()
            if not pump:
                return jsonify({"code": -1, "message": "泵房信息未找到"}), 404
            return jsonify({
                "code": 0,
                "data": {
                    "pump_id": pump.pump_id,
                    "community_name": pump.community_name,
                    "location": pump.location,
                    "latitude": float(pump.latitude),
                    "longitude": float(pump.longitude),
                    "soundproof_cover_count": pump.soundproof_cover_count,
                    "water_supply_type": pump.water_supply_type,
                    "pump_unit_count": pump.pump_unit_count,
                    "pump_rated_power": float(pump.pump_rated_power),
                    "total_devices": pump.total_devices,
                    "online_devices": pump.online_devices,
                }
            }), 200

        elif action == "update":
            pump_id = data.get("pump_id")
            pump = session.query(PumpRoom).filter_by(pump_id=pump_id).first()
            if not pump:
                return jsonify({"code": -1, "message": "泵房信息未找到"}), 404

            pump.community_name = data.get("community_name", pump.community_name)
            pump.location = data.get("location", pump.location)
            pump.latitude = data.get("latitude", pump.latitude)
            pump.longitude = data.get("longitude", pump.longitude)
            pump.soundproof_cover_count = data.get("soundproof_cover_count", pump.soundproof_cover_count)
            pump.water_supply_type = data.get("water_supply_type", pump.water_supply_type)
            pump.pump_unit_count = data.get("pump_unit_count", pump.pump_unit_count)
            pump.pump_rated_power = data.get("pump_rated_power", pump.pump_rated_power)
            pump.total_devices = data.get("total_devices", pump.total_devices)
            pump.online_devices = data.get("online_devices", pump.online_devices)

            session.commit()
            return jsonify({"code": 0, "message": "泵房信息更新成功"}), 200

        elif action == "delete":
            pump_id = data.get("pump_id")
            pump = session.query(PumpRoom).filter_by(pump_id=pump_id).first()
            if not pump:
                return jsonify({"code": -1, "message": "泵房信息未找到"}), 404

            session.delete(pump)
            session.commit()
            return jsonify({"code": 0, "message": "泵房信息删除成功"}), 200

        else:
            return jsonify({"code": -1, "message": "无效的操作"}), 400

    except IntegrityError:
        session.rollback()
        return jsonify({"code": -1, "message": "数据处理失败"}), 400
    except Exception as e:
        session.rollback()
        return jsonify({"code": -1, "message": "发生错误", "error": str(e)}), 500
    finally:
        session.close()
