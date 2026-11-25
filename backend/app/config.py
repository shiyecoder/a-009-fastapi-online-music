# -*- coding: utf-8 -*-
"""项目全局配置"""
import os

# 数据库配置
DB_USER = "root"
DB_PASSWORD = "123456"
DB_HOST = "127.0.0.1"
DB_PORT = 3306
DB_NAME = "music"

# SQLAlchemy 数据库连接 URL
DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8mb4"

# JWT 配置
SECRET_KEY = "REPLACED_SENSITIVE_PLACEHOLDER"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7  # 7 天

# 文件上传根目录（D 盘 + 项目同名目录）
UPLOAD_ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'uploads')

# 各类型子目录
UPLOAD_DIRS = {
    "avatar": os.path.join(UPLOAD_ROOT, "avatar"),
    "cover": os.path.join(UPLOAD_ROOT, "cover"),
    "audio": os.path.join(UPLOAD_ROOT, "audio"),
    "banner": os.path.join(UPLOAD_ROOT, "banner"),
}

# 启动时确保目录存在
for _p in UPLOAD_DIRS.values():
    os.makedirs(_p, exist_ok=True)

# 服务端口
SERVER_HOST = "0.0.0.0"
SERVER_PORT = 8081
