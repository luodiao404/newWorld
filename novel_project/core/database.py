import os
from sqlalchemy import Column, String, Integer, Text, DateTime, ForeignKey, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
import datetime

# --- Docker 适配逻辑 ---
MYSQL_USER = os.getenv("MYSQL_USER", "root")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "password")
MYSQL_HOST = os.getenv("MYSQL_HOST", "localhost")
MYSQL_PORT = os.getenv("MYSQL_PORT", "3306")
MYSQL_DB = os.getenv("MYSQL_DB", "novel_game")

DB_URL = f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DB}?charset=utf8mb4"

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), unique=True, index=True)
    hashed_password = Column(String(100))
    # 核心：记录用户当前正在玩的那个世界，强制执行“一次只能玩一个”
    active_world_id = Column(String(50), nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.now)

class GameSaveModel(Base):
    __tablename__ = 'game_saves'
    world_id = Column(String(50), primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id')) # 归属用户
    name = Column(String(100))
    theme = Column(String(50))
    current_turn = Column(Integer, default=0)
    state_json = Column(Text(4294967295)) 
    updated_at = Column(DateTime, default=datetime.datetime.now, onupdate=datetime.datetime.now)

# 初始化引擎
engine = create_engine(DB_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    Base.metadata.create_all(bind=engine)
