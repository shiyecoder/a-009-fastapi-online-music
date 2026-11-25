# -*- coding: utf-8 -*-
"""认证相关接口：登录、注册"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import models, schemas, deps
from ..database import get_db

router = APIRouter(prefix="/api/auth", tags=["认证"])


@router.post("/login")
def login(body: schemas.LoginIn, db: Session = Depends(get_db)):
    """账号密码登录"""
    user = db.query(models.SysUser).filter(models.SysUser.username == body.username).first()
    if not user or not deps.verify_password(body.password, user.password):
        return deps.fail("账号或密码错误")
    if user.status == 0:
        return deps.fail("账号已禁用")
    role = db.query(models.SysRole).filter(models.SysRole.id == user.role_id).first()
    token = deps.create_token({"uid": user.id, "username": user.username})
    return deps.ok({
        "token": token,
        "userInfo": {
            "id": user.id,
            "username": user.username,
            "nickname": user.nickname,
            "avatar": user.avatar,
            "role_id": user.role_id,
            "role_code": role.code if role else "user",
            "role_name": role.name if role else "用户",
        }
    })


@router.post("/register")
def register(body: schemas.RegisterIn, db: Session = Depends(get_db)):
    """普通用户注册"""
    if db.query(models.SysUser).filter(models.SysUser.username == body.username).first():
        return deps.fail("账号已存在")
    user = models.SysUser(
        username=body.username,
        password=deps.hash_password(body.password),
        nickname=body.nickname or body.username,
        role_id=3,  # 默认普通用户
        status=1,
    )
    db.add(user)
    db.commit()
    return deps.ok(msg="注册成功")


@router.get("/me")
def me(user: models.SysUser = Depends(deps.get_current_user), db: Session = Depends(get_db)):
    """获取当前登录用户信息"""
    role = db.query(models.SysRole).filter(models.SysRole.id == user.role_id).first()
    return deps.ok({
        "id": user.id,
        "username": user.username,
        "nickname": user.nickname,
        "avatar": user.avatar,
        "gender": user.gender,
        "birthday": user.birthday,
        "signature": user.signature,
        "phone": user.phone,
        "email": user.email,
        "role_id": user.role_id,
        "role_code": role.code if role else "user",
        "role_name": role.name if role else "用户",
    })
