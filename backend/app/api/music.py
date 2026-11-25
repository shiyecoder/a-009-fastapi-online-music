# -*- coding: utf-8 -*-
"""音乐相关：分类/歌手/歌曲/歌单/评论/收藏/轮播"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_, desc
from datetime import datetime
from .. import models, schemas, deps
from ..database import get_db

router = APIRouter(prefix="/api", tags=["音乐"])


# ----------- 分类 -----------
@router.get("/category/page")
def category_page(page: int = 1, pageSize: int = 10, keyword: str = "",
                  db: Session = Depends(get_db), _=Depends(deps.get_current_user)):
    q = db.query(models.Category)
    if keyword:
        q = q.filter(models.Category.name.like(f"%{keyword}%"))
    total = q.count()
    rows = q.order_by(models.Category.sort).offset((page - 1) * pageSize).limit(pageSize).all()
    return deps.ok({"list": [{"id": c.id, "name": c.name, "sort": c.sort,
                              "create_time": c.create_time} for c in rows], "total": total})


@router.get("/category/all")
def category_all(db: Session = Depends(get_db)):
    rows = db.query(models.Category).order_by(models.Category.sort).all()
    return deps.ok([{"id": c.id, "name": c.name} for c in rows])


@router.post("/category/save")
def category_save(body: schemas.CategoryIn, db: Session = Depends(get_db),
                  _=Depends(deps.get_current_user)):
    if body.id:
        c = db.query(models.Category).filter(models.Category.id == body.id).first()
        if not c:
            return deps.fail("分类不存在")
        c.name, c.sort = body.name, body.sort
    else:
        db.add(models.Category(name=body.name, sort=body.sort))
    db.commit()
    return deps.ok(msg="保存成功")


@router.delete("/category/{cid}")
def category_delete(cid: int, db: Session = Depends(get_db),
                    _=Depends(deps.get_current_user)):
    db.query(models.Category).filter(models.Category.id == cid).delete()
    db.commit()
    return deps.ok(msg="删除成功")


# ----------- 歌手 -----------
@router.get("/singer/page")
def singer_page(page: int = 1, pageSize: int = 10, keyword: str = "",
                db: Session = Depends(get_db)):
    q = db.query(models.Singer)
    if keyword:
        q = q.filter(models.Singer.name.like(f"%{keyword}%"))
    total = q.count()
    rows = q.order_by(models.Singer.id.desc()).offset((page - 1) * pageSize).limit(pageSize).all()
    return deps.ok({"list": [{"id": s.id, "name": s.name, "avatar": s.avatar,
                              "gender": s.gender, "region": s.region,
                              "intro": s.intro, "create_time": s.create_time}
                             for s in rows], "total": total})


@router.get("/singer/all")
def singer_all(db: Session = Depends(get_db)):
    rows = db.query(models.Singer).all()
    return deps.ok([{"id": s.id, "name": s.name, "avatar": s.avatar} for s in rows])


@router.get("/singer/{sid}")
def singer_get(sid: int, db: Session = Depends(get_db)):
    s = db.query(models.Singer).filter(models.Singer.id == sid).first()
    if not s:
        return deps.fail("歌手不存在")
    return deps.ok({"id": s.id, "name": s.name, "avatar": s.avatar,
                    "gender": s.gender, "region": s.region, "intro": s.intro})


@router.post("/singer/save")
def singer_save(body: schemas.SingerIn, db: Session = Depends(get_db),
                _=Depends(deps.get_current_user)):
    if body.id:
        s = db.query(models.Singer).filter(models.Singer.id == body.id).first()
        if not s:
            return deps.fail("歌手不存在")
        s.name, s.avatar, s.gender, s.region, s.intro = body.name, body.avatar, body.gender, body.region, body.intro
    else:
        db.add(models.Singer(name=body.name, avatar=body.avatar, gender=body.gender,
                             region=body.region, intro=body.intro))
    db.commit()
    return deps.ok(msg="保存成功")


@router.delete("/singer/{sid}")
def singer_delete(sid: int, db: Session = Depends(get_db),
                  _=Depends(deps.get_current_user)):
    db.query(models.Singer).filter(models.Singer.id == sid).delete()
    db.commit()
    return deps.ok(msg="删除成功")


# ----------- 歌曲 -----------
def _song_to_dict(s, singer_map, cat_map):
    return {
        "id": s.id, "name": s.name, "cover": s.cover, "url": s.url,
        "singer_id": s.singer_id, "singer_name": singer_map.get(s.singer_id, ""),
        "category_id": s.category_id, "category_name": cat_map.get(s.category_id, ""),
        "lyric": s.lyric, "play_count": s.play_count, "duration": s.duration,
        "create_time": s.create_time,
    }


@router.get("/song/page")
def song_page(page: int = 1, pageSize: int = 10, keyword: str = "",
              category_id: int = 0, singer_id: int = 0,
              db: Session = Depends(get_db)):
    q = db.query(models.Song)
    if keyword:
        q = q.filter(models.Song.name.like(f"%{keyword}%"))
    if category_id:
        q = q.filter(models.Song.category_id == category_id)
    if singer_id:
        q = q.filter(models.Song.singer_id == singer_id)
    total = q.count()
    rows = q.order_by(models.Song.id.desc()).offset((page - 1) * pageSize).limit(pageSize).all()
    singer_map = {x.id: x.name for x in db.query(models.Singer).all()}
    cat_map = {x.id: x.name for x in db.query(models.Category).all()}
    return deps.ok({"list": [_song_to_dict(s, singer_map, cat_map) for s in rows], "total": total})


@router.get("/song/hot")
def song_hot(limit: int = 10, db: Session = Depends(get_db)):
    """热门歌曲（按播放量）"""
    rows = db.query(models.Song).order_by(desc(models.Song.play_count)).limit(limit).all()
    singer_map = {x.id: x.name for x in db.query(models.Singer).all()}
    cat_map = {x.id: x.name for x in db.query(models.Category).all()}
    return deps.ok([_song_to_dict(s, singer_map, cat_map) for s in rows])


@router.get("/song/new")
def song_new(limit: int = 8, db: Session = Depends(get_db)):
    """新歌"""
    rows = db.query(models.Song).order_by(desc(models.Song.create_time)).limit(limit).all()
    singer_map = {x.id: x.name for x in db.query(models.Singer).all()}
    cat_map = {x.id: x.name for x in db.query(models.Category).all()}
    return deps.ok([_song_to_dict(s, singer_map, cat_map) for s in rows])


@router.get("/song/{sid}")
def song_get(sid: int, db: Session = Depends(get_db)):
    s = db.query(models.Song).filter(models.Song.id == sid).first()
    if not s:
        return deps.fail("歌曲不存在")
    s.play_count = (s.play_count or 0) + 1
    db.commit()
    singer_map = {x.id: x.name for x in db.query(models.Singer).all()}
    cat_map = {x.id: x.name for x in db.query(models.Category).all()}
    return deps.ok(_song_to_dict(s, singer_map, cat_map))


@router.post("/song/play/{sid}")
def song_play(sid: int, db: Session = Depends(get_db)):
    """点击播放：仅累加播放量，返回最新值。无需登录。"""
    s = db.query(models.Song).filter(models.Song.id == sid).first()
    if not s:
        return deps.fail("歌曲不存在")
    s.play_count = (s.play_count or 0) + 1
    db.commit()
    return deps.ok({"id": s.id, "play_count": s.play_count})


@router.post("/song/save")
def song_save(body: schemas.SongIn, db: Session = Depends(get_db),
              _=Depends(deps.get_current_user)):
    if body.id:
        s = db.query(models.Song).filter(models.Song.id == body.id).first()
        if not s:
            return deps.fail("歌曲不存在")
        for k in ["name", "cover", "url", "singer_id", "category_id", "lyric", "duration"]:
            v = getattr(body, k)
            if v is not None:
                setattr(s, k, v)
    else:
        db.add(models.Song(name=body.name, cover=body.cover, url=body.url,
                           singer_id=body.singer_id, category_id=body.category_id,
                           lyric=body.lyric, duration=body.duration, play_count=0))
    db.commit()
    return deps.ok(msg="保存成功")


@router.delete("/song/{sid}")
def song_delete(sid: int, db: Session = Depends(get_db),
                _=Depends(deps.get_current_user)):
    db.query(models.Song).filter(models.Song.id == sid).delete()
    db.query(models.PlaylistSong).filter(models.PlaylistSong.song_id == sid).delete()
    db.query(models.Comment).filter(models.Comment.song_id == sid).delete()
    db.query(models.Collect).filter(models.Collect.song_id == sid).delete()
    db.commit()
    return deps.ok(msg="删除成功")


# ----------- 歌单 -----------
@router.get("/playlist/page")
def playlist_page(page: int = 1, pageSize: int = 10, keyword: str = "",
                  db: Session = Depends(get_db)):
    q = db.query(models.Playlist)
    if keyword:
        q = q.filter(models.Playlist.name.like(f"%{keyword}%"))
    total = q.count()
    rows = q.order_by(models.Playlist.id.desc()).offset((page - 1) * pageSize).limit(pageSize).all()
    user_map = {u.id: u.nickname or u.username for u in db.query(models.SysUser).all()}
    return deps.ok({"list": [{"id": p.id, "name": p.name, "cover": p.cover,
                              "description": p.description, "user_id": p.user_id,
                              "user_name": user_map.get(p.user_id, ""),
                              "play_count": p.play_count,
                              "create_time": p.create_time} for p in rows], "total": total})


@router.get("/playlist/{pid}")
def playlist_get(pid: int, db: Session = Depends(get_db)):
    p = db.query(models.Playlist).filter(models.Playlist.id == pid).first()
    if not p:
        return deps.fail("歌单不存在")
    p.play_count = (p.play_count or 0) + 1
    db.commit()
    # 关联歌曲
    ps = db.query(models.PlaylistSong).filter(models.PlaylistSong.playlist_id == pid).all()
    sids = [x.song_id for x in ps]
    songs = db.query(models.Song).filter(models.Song.id.in_(sids)).all() if sids else []
    singer_map = {x.id: x.name for x in db.query(models.Singer).all()}
    cat_map = {x.id: x.name for x in db.query(models.Category).all()}
    return deps.ok({
        "id": p.id, "name": p.name, "cover": p.cover, "description": p.description,
        "user_id": p.user_id, "play_count": p.play_count, "create_time": p.create_time,
        "songs": [_song_to_dict(s, singer_map, cat_map) for s in songs],
    })


@router.post("/playlist/save")
def playlist_save(body: schemas.PlaylistIn, db: Session = Depends(get_db),
                  user: models.SysUser = Depends(deps.get_current_user)):
    if body.id:
        p = db.query(models.Playlist).filter(models.Playlist.id == body.id).first()
        if not p:
            return deps.fail("歌单不存在")
        p.name, p.cover, p.description = body.name, body.cover, body.description
    else:
        db.add(models.Playlist(name=body.name, cover=body.cover, description=body.description,
                               user_id=user.id, play_count=0))
    db.commit()
    return deps.ok(msg="保存成功")


@router.delete("/playlist/{pid}")
def playlist_delete(pid: int, db: Session = Depends(get_db),
                    _=Depends(deps.get_current_user)):
    db.query(models.Playlist).filter(models.Playlist.id == pid).delete()
    db.query(models.PlaylistSong).filter(models.PlaylistSong.playlist_id == pid).delete()
    db.commit()
    return deps.ok(msg="删除成功")


@router.post("/playlist/song/add")
def playlist_song_add(body: schemas.PlaylistSongIn, db: Session = Depends(get_db),
                      _=Depends(deps.get_current_user)):
    exist = db.query(models.PlaylistSong).filter(
        models.PlaylistSong.playlist_id == body.playlist_id,
        models.PlaylistSong.song_id == body.song_id).first()
    if exist:
        return deps.fail("已添加")
    db.add(models.PlaylistSong(playlist_id=body.playlist_id, song_id=body.song_id))
    db.commit()
    return deps.ok(msg="添加成功")


@router.delete("/playlist/song")
def playlist_song_remove(playlist_id: int, song_id: int,
                         db: Session = Depends(get_db),
                         _=Depends(deps.get_current_user)):
    db.query(models.PlaylistSong).filter(
        models.PlaylistSong.playlist_id == playlist_id,
        models.PlaylistSong.song_id == song_id).delete()
    db.commit()
    return deps.ok(msg="移除成功")


# ----------- 评论 -----------
@router.get("/comment/page")
def comment_page(page: int = 1, pageSize: int = 10, song_id: int = 0,
                 keyword: str = "", db: Session = Depends(get_db)):
    q = db.query(models.Comment)
    if song_id:
        q = q.filter(models.Comment.song_id == song_id)
    if keyword:
        q = q.filter(models.Comment.content.like(f"%{keyword}%"))
    total = q.count()
    rows = q.order_by(models.Comment.id.desc()).offset((page - 1) * pageSize).limit(pageSize).all()
    user_map = {u.id: (u.nickname or u.username, u.avatar) for u in db.query(models.SysUser).all()}
    song_map = {s.id: s.name for s in db.query(models.Song).all()}
    data = []
    for c in rows:
        u = user_map.get(c.user_id, ("匿名", None))
        data.append({"id": c.id, "user_id": c.user_id, "user_name": u[0], "avatar": u[1],
                     "song_id": c.song_id, "song_name": song_map.get(c.song_id, ""),
                     "content": c.content, "like_count": c.like_count,
                     "create_time": c.create_time})
    return deps.ok({"list": data, "total": total})


@router.post("/comment/add")
def comment_add(body: schemas.CommentIn,
                user: models.SysUser = Depends(deps.get_current_user),
                db: Session = Depends(get_db)):
    db.add(models.Comment(user_id=user.id, song_id=body.song_id, content=body.content, like_count=0))
    db.commit()
    return deps.ok(msg="评论成功")


@router.delete("/comment/{cid}")
def comment_delete(cid: int, db: Session = Depends(get_db),
                   _=Depends(deps.get_current_user)):
    db.query(models.Comment).filter(models.Comment.id == cid).delete()
    db.commit()
    return deps.ok(msg="删除成功")


@router.post("/comment/like/{cid}")
def comment_like(cid: int, db: Session = Depends(get_db),
                 user: models.SysUser = Depends(deps.get_current_user)):
    c = db.query(models.Comment).filter(models.Comment.id == cid).first()
    if not c:
        return deps.fail("评论不存在")
    # 同一用户对同一评论只能点赞一次：再次调用则取消点赞
    exist = db.query(models.CommentLike).filter(
        models.CommentLike.user_id == user.id,
        models.CommentLike.comment_id == cid).first()
    if exist:
        db.delete(exist)
        c.like_count = max(0, (c.like_count or 0) - 1)
        db.commit()
        return deps.ok({"liked": False, "like_count": c.like_count}, msg="已取消点赞")
    db.add(models.CommentLike(user_id=user.id, comment_id=cid))
    c.like_count = (c.like_count or 0) + 1
    db.commit()
    return deps.ok({"liked": True, "like_count": c.like_count}, msg="点赞成功")


# ----------- 收藏 -----------
@router.post("/collect/{song_id}")
def collect_add(song_id: int, db: Session = Depends(get_db),
                user: models.SysUser = Depends(deps.get_current_user)):
    exist = db.query(models.Collect).filter(
        models.Collect.user_id == user.id,
        models.Collect.song_id == song_id).first()
    if exist:
        db.delete(exist)
        db.commit()
        return deps.ok({"collected": False}, msg="已取消收藏")
    db.add(models.Collect(user_id=user.id, song_id=song_id))
    db.commit()
    return deps.ok({"collected": True}, msg="收藏成功")


@router.get("/collect/check/{song_id}")
def collect_check(song_id: int, db: Session = Depends(get_db),
                  user: models.SysUser = Depends(deps.get_current_user)):
    exist = db.query(models.Collect).filter(
        models.Collect.user_id == user.id,
        models.Collect.song_id == song_id).first()
    return deps.ok({"collected": bool(exist)})


@router.get("/collect/page")
def collect_page(page: int = 1, pageSize: int = 10,
                 db: Session = Depends(get_db),
                 user: models.SysUser = Depends(deps.get_current_user)):
    q = db.query(models.Collect).filter(models.Collect.user_id == user.id)
    total = q.count()
    rows = q.order_by(models.Collect.id.desc()).offset((page - 1) * pageSize).limit(pageSize).all()
    sids = [r.song_id for r in rows]
    songs = db.query(models.Song).filter(models.Song.id.in_(sids)).all() if sids else []
    singer_map = {x.id: x.name for x in db.query(models.Singer).all()}
    cat_map = {x.id: x.name for x in db.query(models.Category).all()}
    s_map = {s.id: _song_to_dict(s, singer_map, cat_map) for s in songs}
    data = []
    for r in rows:
        item = s_map.get(r.song_id)
        if item:
            item = dict(item)
            item["collect_id"] = r.id
            item["collect_time"] = r.create_time
            data.append(item)
    return deps.ok({"list": data, "total": total})


# ----------- 轮播图 -----------
@router.get("/banner/page")
def banner_page(page: int = 1, pageSize: int = 10, keyword: str = "",
                db: Session = Depends(get_db), _=Depends(deps.get_current_user)):
    q = db.query(models.Banner)
    if keyword:
        q = q.filter(models.Banner.title.like(f"%{keyword}%"))
    total = q.count()
    rows = q.order_by(models.Banner.sort).offset((page - 1) * pageSize).limit(pageSize).all()
    return deps.ok({"list": [{"id": b.id, "title": b.title, "image": b.image,
                              "link": b.link, "sort": b.sort,
                              "create_time": b.create_time} for b in rows], "total": total})


@router.get("/banner/list")
def banner_list(db: Session = Depends(get_db)):
    rows = db.query(models.Banner).order_by(models.Banner.sort).all()
    return deps.ok([{"id": b.id, "title": b.title, "image": b.image, "link": b.link} for b in rows])


@router.post("/banner/save")
def banner_save(body: schemas.BannerIn, db: Session = Depends(get_db),
                _=Depends(deps.get_current_user)):
    if body.id:
        b = db.query(models.Banner).filter(models.Banner.id == body.id).first()
        if not b:
            return deps.fail("轮播不存在")
        b.title, b.image, b.link, b.sort = body.title, body.image, body.link, body.sort
    else:
        db.add(models.Banner(title=body.title, image=body.image, link=body.link, sort=body.sort))
    db.commit()
    return deps.ok(msg="保存成功")


@router.delete("/banner/{bid}")
def banner_delete(bid: int, db: Session = Depends(get_db),
                  _=Depends(deps.get_current_user)):
    db.query(models.Banner).filter(models.Banner.id == bid).delete()
    db.commit()
    return deps.ok(msg="删除成功")
