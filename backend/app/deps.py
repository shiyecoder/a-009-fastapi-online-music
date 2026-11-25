# -*- coding: utf-8 -*-
"""通用工具：JWT、密码、响应"""
from datetime import datetime, timedelta
from typing import Any, Optional
from jose import jwt, JWTError
from passlib.context import CryptContext
from fastapi import Depends, HTTPException, Header
from sqlalchemy.orm import Session
from .config import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES
from .database import get_db
from . import models

# 密码上下文
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(pwd: str) -> str:
    """加密密码"""
    return pwd_context.hash(pwd)


def verify_password(plain: str, hashed: str) -> bool:
    """验证密码"""
    try:
        return pwd_context.verify(plain, hashed)
    except Exception:
        return False


def create_token(data: dict) -> str:
    """生成 JWT"""
    payload = data.copy()
    payload.update({"exp": datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)})
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def decode_token(token: str) -> Optional[dict]:
    """解析 JWT"""
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except JWTError:
        return None


def ok(data: Any = None, msg: str = "ok") -> dict:
    """成功响应"""
    return {"code": 200, "msg": msg, "data": data}


def fail(msg: str = "error", code: int = 500) -> dict:
    """失败响应"""
    return {"code": code, "msg": msg, "data": None}


def get_current_user(
    authorization: Optional[str] = Header(None),
    db: Session = Depends(get_db),
) -> models.SysUser:
    """从请求头中解析当前登录用户"""
    if not authorization:
        raise HTTPException(status_code=401, detail="未登录")
    token = authorization.replace("Bearer ", "").strip()
    payload = decode_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="token 无效")
    user = db.query(models.SysUser).filter(models.SysUser.id == payload.get("uid")).first()
    if not user:
        raise HTTPException(status_code=401, detail="用户不存在")
    return user
