# -*- coding: utf-8 -*-
"""角色与菜单"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import models, schemas, deps
from ..database import get_db

router = APIRouter(prefix="/api", tags=["角色菜单"])


# ------------- 角色 -------------
@router.get("/role/page")
def role_page(page: int = 1, pageSize: int = 10, keyword: str = "",
              db: Session = Depends(get_db), _=Depends(deps.get_current_user)):
    q = db.query(models.SysRole)
    if keyword:
        q = q.filter(models.SysRole.name.like(f"%{keyword}%"))
    total = q.count()
    rows = q.order_by(models.SysRole.id).offset((page - 1) * pageSize).limit(pageSize).all()
    return deps.ok({"list": [{"id": r.id, "name": r.name, "code": r.code,
                              "remark": r.remark, "create_time": r.create_time}
                             for r in rows], "total": total})


@router.get("/role/all")
def role_all(db: Session = Depends(get_db), _=Depends(deps.get_current_user)):
    rows = db.query(models.SysRole).all()
    return deps.ok([{"id": r.id, "name": r.name, "code": r.code} for r in rows])


@router.post("/role/save")
def role_save(body: schemas.RoleIn, db: Session = Depends(get_db),
              _=Depends(deps.get_current_user)):
    if body.id:
        r = db.query(models.SysRole).filter(models.SysRole.id == body.id).first()
        if not r:
            return deps.fail("角色不存在")
        r.name, r.code, r.remark = body.name, body.code, body.remark
    else:
        db.add(models.SysRole(name=body.name, code=body.code, remark=body.remark))
    db.commit()
    return deps.ok(msg="保存成功")


@router.delete("/role/{rid}")
def role_delete(rid: int, db: Session = Depends(get_db),
                _=Depends(deps.get_current_user)):
    db.query(models.SysRole).filter(models.SysRole.id == rid).delete()
    db.query(models.SysRoleMenu).filter(models.SysRoleMenu.role_id == rid).delete()
    db.commit()
    return deps.ok(msg="删除成功")


# ------------- 菜单 -------------
def _build_tree(menus, parent_id=0):
    """构建菜单树"""
    tree = []
    for m in menus:
        if m["parent_id"] == parent_id:
            children = _build_tree(menus, m["id"])
            if children:
                m["children"] = children
            tree.append(m)
    return tree


@router.get("/menu/list")
def menu_list(db: Session = Depends(get_db), _=Depends(deps.get_current_user)):
    """所有菜单（树形）"""
    rows = db.query(models.SysMenu).order_by(models.SysMenu.sort).all()
    data = [{"id": m.id, "parent_id": m.parent_id, "name": m.name,
             "path": m.path, "icon": m.icon, "sort": m.sort,
             "create_time": m.create_time} for m in rows]
    return deps.ok(_build_tree(data))


@router.get("/menu/all")
def menu_all(db: Session = Depends(get_db), _=Depends(deps.get_current_user)):
    """所有菜单平铺（含菜单管理）- 仅供菜单管理页内部使用"""
    rows = db.query(models.SysMenu).order_by(models.SysMenu.sort).all()
    return deps.ok([{"id": m.id, "parent_id": m.parent_id, "name": m.name,
                     "path": m.path, "icon": m.icon} for m in rows])


@router.get("/menu/assignable")
def menu_assignable(db: Session = Depends(get_db), _=Depends(deps.get_current_user)):
    """可分配菜单（隐藏菜单管理 path=/admin/menu）"""
    rows = db.query(models.SysMenu).order_by(models.SysMenu.sort).all()
    # 找到菜单管理本身的 id 进行排除
    hidden_ids = [m.id for m in rows if m.path == "/admin/menu"]
    data = [{"id": m.id, "parent_id": m.parent_id, "name": m.name,
             "path": m.path, "icon": m.icon, "sort": m.sort}
            for m in rows if m.id not in hidden_ids]
    return deps.ok(_build_tree(data))


@router.get("/menu/my")
def menu_my(user: models.SysUser = Depends(deps.get_current_user),
            db: Session = Depends(get_db)):
    """获取当前用户角色所拥有的菜单（动态菜单）"""
    role = db.query(models.SysRole).filter(models.SysRole.id == user.role_id).first()
    if role and role.code == "admin":
        rows = db.query(models.SysMenu).order_by(models.SysMenu.sort).all()
    else:
        rm = db.query(models.SysRoleMenu).filter(models.SysRoleMenu.role_id == user.role_id).all()
        ids = [x.menu_id for x in rm]
        rows = db.query(models.SysMenu).filter(models.SysMenu.id.in_(ids)).order_by(models.SysMenu.sort).all()
    # 菜单管理在侧边栏隐藏（页面仍可通过路由访问）
    data = [{"id": m.id, "parent_id": m.parent_id, "name": m.name,
             "path": m.path, "icon": m.icon, "sort": m.sort}
            for m in rows if m.path != "/admin/menu"]
    return deps.ok(_build_tree(data))


@router.post("/menu/save")
def menu_save(body: schemas.MenuIn, db: Session = Depends(get_db),
              _=Depends(deps.get_current_user)):
    if body.id:
        m = db.query(models.SysMenu).filter(models.SysMenu.id == body.id).first()
        if not m:
            return deps.fail("菜单不存在")
        m.parent_id, m.name, m.path, m.icon, m.sort = body.parent_id, body.name, body.path, body.icon, body.sort
    else:
        db.add(models.SysMenu(parent_id=body.parent_id, name=body.name,
                              path=body.path, icon=body.icon, sort=body.sort))
    db.commit()
    return deps.ok(msg="保存成功")


@router.delete("/menu/{mid}")
def menu_delete(mid: int, db: Session = Depends(get_db),
                _=Depends(deps.get_current_user)):
    db.query(models.SysMenu).filter(models.SysMenu.id == mid).delete()
    db.query(models.SysRoleMenu).filter(models.SysRoleMenu.menu_id == mid).delete()
    db.commit()
    return deps.ok(msg="删除成功")


@router.get("/role/menus/{rid}")
def role_menus(rid: int, db: Session = Depends(get_db),
               _=Depends(deps.get_current_user)):
    """获取某角色拥有的菜单 id 列表"""
    rows = db.query(models.SysRoleMenu).filter(models.SysRoleMenu.role_id == rid).all()
    return deps.ok([r.menu_id for r in rows])


@router.post("/role/assign")
def role_assign(body: schemas.AssignMenuIn, db: Session = Depends(get_db),
                _=Depends(deps.get_current_user)):
    """为角色分配菜单"""
    db.query(models.SysRoleMenu).filter(models.SysRoleMenu.role_id == body.role_id).delete()
    for mid in body.menu_ids:
        db.add(models.SysRoleMenu(role_id=body.role_id, menu_id=mid))
    db.commit()
    return deps.ok(msg="分配成功")
