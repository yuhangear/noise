from flask import Blueprint, request, jsonify
from sqlalchemy.exc import IntegrityError
from database import Database, User  # 假设你的数据库类在 database.py 文件中
import jwt
import datetime

SECRET_KEY = "123456"  # 生成 JWT 的密钥

user_bp = Blueprint('user', __name__)
db = Database(user="root", password="123456", host="127.0.0.1", database="NoiseMonitoringSystem")


def generate_token(user):
    """生成 JWT 令牌"""
    payload = {
        "user_id": user.user_id,
        "username": user.name,
        "role": user.role,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)  # 2 小时后过期
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")


@user_bp.route('/users', methods=['POST'])
def handle_user_operations():
    data = request.json
    operation = data.get('operation')

    if operation == 'create':
        return create_user(data)
    elif operation == 'get_all':
        return get_all_users()
    elif operation == 'get':
        user_id = data.get('user_id')
        return get_user(user_id)
    elif operation == 'update':
        user_id = data.get('user_id')
        return update_user(user_id, data)
    elif operation == 'delete':
        user_id = data.get('user_id')
        return delete_user(user_id)
    else:
        return jsonify({"code": -1, "message": "Invalid operation"}), 400


def create_user(data):
    username = data.get('username')
    password = data.get('password')
    role = data.get('role')

    if not username or not password or not role:
        return jsonify({"code": -1, "message": "Missing required fields"}), 400

    session = db.get_session()
    try:
        new_user =  User(name=username ,password=password, role=data.get('role'), community=data.get('community'), permission_level=data.get('privilegeLevel'))
        session.add(new_user)
        session.commit()
        token = generate_token(new_user)
        return jsonify({
            "code": 0,
            "message": "User created successfully",
            "data": {
                "userToken": token,
                "username": new_user.name
            }
        }), 201
    except IntegrityError:
        session.rollback()
        return jsonify({"code": -1, "message": "Username already exists"}), 409
    finally:
        session.close()


def get_all_users():
    session = db.get_session()
    users = session.query(User).all()
    session.close()
    user_list = [{"user_id": user.user_id, "username": user.name, "role": user.role  , "community" : user.community   ,  "privilegeLevel" : user.permission_level  } for user in users]
    print(user_list)
    return jsonify({
        "code": 0,
        "message": "Users retrieved successfully",
        "data": user_list
    }), 200


def get_user(user_id):
    if not user_id:
        return jsonify({"code": -1, "message": "Missing user_id"}), 400

    session = db.get_session()
    user = session.query(User).filter_by(user_id=user_id).first()
    session.close()
    if user:
        return jsonify({
            "code": 0,
            "message": "User retrieved successfully",
            "data": {
                "user_id": user.user_id,
                "username": user.name,
                "role": user.role
            }
        }), 200
    else:
        return jsonify({"code": -1, "message": "User not found"}), 404


def update_user(user_id, data):
    if not user_id:
        return jsonify({"code": -1, "message": "Missing user_id"}), 400

    username = data.get('username')
    password = data.get('password')
    role = data.get('role')

    session = db.get_session()
    user = session.query(User).filter_by(user_id=user_id).first()
    if user:
        if username:
            user.name = username
        if password:
            user.password = password
        if role:
            user.role = role
        try:
            session.commit()
            return jsonify({"code": 0, "message": "User updated successfully"}), 200
        except IntegrityError:
            session.rollback()
            return jsonify({"code": -1, "message": "Username already exists"}), 409
    else:
        session.close()
        return jsonify({"code": -1, "message": "User not found"}), 404


def delete_user(user_id):
    if not user_id:
        return jsonify({"code": -1, "message": "Missing user_id"}), 400

    session = db.get_session()
    user = session.query(User).filter_by(user_id=user_id).first()
    if user:
        session.delete(user)
        session.commit()
        session.close()
        return jsonify({"code": 0, "message": "User deleted successfully"}), 200
    else:
        session.close()
        return jsonify({"code": -1, "message": "User not found"}), 404