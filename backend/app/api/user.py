# -*- coding: utf-8 -*-
"""用户管理 + 个人信息"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_
from .. import models, schemas, deps
from ..database import get_db

router = APIRouter(prefix="/api/user", tags=["用户"])


@router.get("/page")
def page(page: int = 1, pageSize: int = 10, keyword: str = "",
         db: Session = Depends(get_db),
         _: models.SysUser = Depends(deps.get_current_user)):
    """分页查询用户"""
    q = db.query(models.SysUser)
    if keyword:
        q = q.filter(or_(models.SysUser.username.like(f"%{keyword}%"),
                         models.SysUser.nickname.like(f"%{keyword}%")))
    total = q.count()
    rows = q.order_by(models.SysUser.id.desc()).offset((page - 1) * pageSize).limit(pageSize).all()
    role_map = {r.id: r.name for r in db.query(models.SysRole).all()}
    data = []
    for u in rows:
        data.append({
            "id": u.id, "username": u.username, "nickname": u.nickname,
            "avatar": u.avatar, "gender": u.gender, "phone": u.phone,
            "email": u.email, "role_id": u.role_id,
            "role_name": role_map.get(u.role_id, ""),
            "status": u.status, "create_time": u.create_time,
        })
    return deps.ok({"list": data, "total": total})


@router.post("/save")
def save(body: schemas.UserIn, db: Session = Depends(get_db),
         _: models.SysUser = Depends(deps.get_current_user)):
    """新增/编辑用户"""
    if body.id:
        u = db.query(models.SysUser).filter(models.SysUser.id == body.id).first()
        if not u:
            return deps.fail("用户不存在")
        for k, v in body.dict(exclude_unset=True).items():
            if k == "password" and v:
                u.password = deps.hash_password(v)
            elif k != "password" and k != "id":
                setattr(u, k, v)
    else:
        if db.query(models.SysUser).filter(models.SysUser.username == body.username).first():
            return deps.fail("账号已存在")
        u = models.SysUser(
            username=body.username,
            password=deps.hash_password(body.password or "123456"),
            nickname=body.nickname or body.username,
            avatar=body.avatar, gender=body.gender, birthday=body.birthday,
            signature=body.signature, phone=body.phone, email=body.email,
            role_id=body.role_id or 3, status=body.status if body.status is not None else 1,
        )
        db.add(u)
    db.commit()
    return deps.ok(msg="保存成功")


@router.delete("/{uid}")
def delete(uid: int, db: Session = Depends(get_db),
           _: models.SysUser = Depends(deps.get_current_user)):
    """删除用户"""
    db.query(models.SysUser).filter(models.SysUser.id == uid).delete()
    db.commit()
    return deps.ok(msg="删除成功")


@router.put("/profile")
def update_profile(body: schemas.ProfileIn,
                   user: models.SysUser = Depends(deps.get_current_user),
                   db: Session = Depends(get_db)):
    """修改个人信息"""
    for k, v in body.dict(exclude_unset=True).items():
        if v is not None:
            setattr(user, k, v)
    db.commit()
    return deps.ok(msg="保存成功")


@router.put("/password")
def change_password(body: schemas.PasswordIn,
                    user: models.SysUser = Depends(deps.get_current_user),
                    db: Session = Depends(get_db)):
    """修改密码"""
    if not deps.verify_password(body.old_password, user.password):
        return deps.fail("原密码错误")
    user.password = deps.hash_password(body.new_password)
    db.commit()
    return deps.ok(msg="密码修改成功")
