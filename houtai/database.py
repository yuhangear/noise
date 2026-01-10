from sqlalchemy import create_engine, Column, Integer, String, DECIMAL, Enum, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker

# 创建 ORM 基类
Base = declarative_base()

# 用户表
class User(Base):
    __tablename__ = 'users'
    
    user_id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), nullable=False)
    role = Column(Enum('管理员', '用户'), nullable=False)
    community = Column(String(100), nullable=False)
    permission_level = Column(Integer, nullable=False)
    password =  Column(String(255), nullable=False)

# 泵房信息表
class PumpRoom(Base):
    __tablename__ = 'pump_rooms'
    
    pump_id = Column(Integer, primary_key=True, autoincrement=True)
    community_name = Column(String(100), nullable=False)
    location = Column(String(255), nullable=False)
    latitude = Column(DECIMAL(10, 6), nullable=False)
    longitude = Column(DECIMAL(10, 6), nullable=False)
    soundproof_cover_count = Column(Integer, nullable=False)
    water_supply_type = Column(String(100), nullable=False)
    pump_unit_count = Column(Integer, nullable=False)
    pump_rated_power = Column(DECIMAL(10, 2), nullable=False)
    total_devices = Column(Integer, nullable=False)
    online_devices = Column(Integer, nullable=False)

# 设备管理表
class Device(Base):
    __tablename__ = 'devices'
    
    device_id = Column(Integer, primary_key=True, autoincrement=True)
    device_name = Column(String(100), nullable=False)
    device_type = Column(Enum('麦克风阵列', '声级器', '振动传感器'), nullable=False)
    device_threshold = Column(DECIMAL(10, 2), nullable=False)
    pump_id = Column(Integer, ForeignKey('pump_rooms.pump_id'), nullable=False)
    data_stream_url = Column(String(255), nullable=False)
    send_type = Column(String(255), nullable=False)

# 数据库管理类
class Database:
    def __init__(self, user, password, host, database):
        self.engine = create_engine(f"mysql+pymysql://{user}:{password}@{host}/{database}")
        self.Session = sessionmaker(bind=self.engine)
        Base.metadata.create_all(self.engine)  # 创建表结构

    def get_session(self):
        return self.Session()

    def add_data(self, data):
        """插入数据"""
        session = self.get_session()
        try:
            session.add(data)
            session.commit()
        except Exception as e:
            session.rollback()
            print("Error:", e)
        finally:
            session.close()

    def get_users(self):
        """查询所有用户"""
        session = self.get_session()
        users = session.query(User).all()
        session.close()
        return users

    def delete_user(self, user_id):
        """删除用户"""
        session = self.get_session()
        try:
            user = session.query(User).filter_by(user_id=user_id).first()
            if user:
                session.delete(user)
                session.commit()
        except Exception as e:
            session.rollback()
            print("Error:", e)
        finally:
            session.close()

    def update_user_role(self, user_id, new_role):
        """更新用户角色"""
        session = self.get_session()
        try:
            user = session.query(User).filter_by(user_id=user_id).first()
            if user:
                user.role = new_role
                session.commit()
        except Exception as e:
            session.rollback()
            print("Error:", e)
        finally:
            session.close()
