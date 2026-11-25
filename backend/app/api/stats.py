# -*- coding: utf-8 -*-
"""数据统计：后台首页图表"""
from datetime import datetime, timedelta
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from .. import models, deps
from ..database import get_db

router = APIRouter(prefix="/api/stats", tags=["统计"])


@router.get("/overview")
def overview(db: Session = Depends(get_db), _=Depends(deps.get_current_user)):
    """卡片数字 + 各类图表数据"""
    user_count = db.query(models.SysUser).count()
    song_count = db.query(models.Song).count()
    playlist_count = db.query(models.Playlist).count()
    comment_count = db.query(models.Comment).count()
    singer_count = db.query(models.Singer).count()

    # 性别分布
    gender_rows = db.query(models.SysUser.gender, func.count(models.SysUser.id)).group_by(models.SysUser.gender).all()
    gender_data = [{"name": g or "未知", "value": c} for g, c in gender_rows]

    # 各分类歌曲数
    cat_rows = db.query(models.Category.name, func.count(models.Song.id)).outerjoin(
        models.Song, models.Song.category_id == models.Category.id
    ).group_by(models.Category.id).all()
    category_data = [{"name": n, "value": c} for n, c in cat_rows]

    # 最近 7 天新增用户
    today = datetime.now().date()
    days = [(today - timedelta(days=i)) for i in range(6, -1, -1)]
    user_trend = []
    comment_trend = []
    for d in days:
        start = datetime.combine(d, datetime.min.time())
        end = start + timedelta(days=1)
        u = db.query(models.SysUser).filter(models.SysUser.create_time >= start,
                                            models.SysUser.create_time < end).count()
        c = db.query(models.Comment).filter(models.Comment.create_time >= start,
                                            models.Comment.create_time < end).count()
        user_trend.append({"date": d.strftime("%m-%d"), "value": u})
        comment_trend.append({"date": d.strftime("%m-%d"), "value": c})

    # 歌手作品 Top10
    singer_top = db.query(models.Singer.name, func.count(models.Song.id).label("cnt")).join(
        models.Song, models.Song.singer_id == models.Singer.id
    ).group_by(models.Singer.id).order_by(desc("cnt")).limit(10).all()
    singer_top_data = [{"name": n, "value": c} for n, c in singer_top]

    # 热门歌曲播放量 Top10
    hot_songs = db.query(models.Song).order_by(desc(models.Song.play_count)).limit(10).all()
    singer_map = {x.id: x.name for x in db.query(models.Singer).all()}
    hot_data = [{"name": s.name, "singer": singer_map.get(s.singer_id, ""),
                 "play_count": s.play_count or 0, "cover": s.cover} for s in hot_songs]

    return deps.ok({
        "card": {
            "user": user_count, "song": song_count, "playlist": playlist_count,
            "comment": comment_count, "singer": singer_count,
        },
        "gender": gender_data,
        "category": category_data,
        "userTrend": user_trend,
        "commentTrend": comment_trend,
        "singerTop": singer_top_data,
        "hotSongs": hot_data,
    })
