# -*- coding: utf-8 -*-
"""SQLAlchemy ORM 模型定义"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, BigInteger
from .database import Base


class SysUser(Base):
    """系统用户表（管理员 + 普通用户共用）"""
    __tablename__ = "sys_user"
    id = Column(Integer, primary_key=True, autoincrement=True, comment="主键")
    username = Column(String(50), unique=True, nullable=False, comment="账号")
    password = Column(String(255), nullable=False, comment="密码（bcrypt）")
    nickname = Column(String(50), comment="昵称")
    avatar = Column(String(255), comment="头像")
    gender = Column(String(10), default="未知", comment="性别")
    birthday = Column(String(20), comment="生日")
    signature = Column(String(255), comment="个性签名")
    phone = Column(String(20), comment="手机号")
    email = Column(String(100), comment="邮箱")
    role_id = Column(Integer, ForeignKey("sys_role.id"), comment="角色 id")
    status = Column(Integer, default=1, comment="状态 1=启用 0=禁用")
    create_time = Column(DateTime, default=datetime.now, comment="创建时间")


class SysRole(Base):
    """角色表"""
    __tablename__ = "sys_role"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), nullable=False, comment="角色名")
    code = Column(String(50), unique=True, nullable=False, comment="角色编码")
    remark = Column(String(255), comment="备注")
    create_time = Column(DateTime, default=datetime.now)


class SysMenu(Base):
    """菜单表"""
    __tablename__ = "sys_menu"
    id = Column(Integer, primary_key=True, autoincrement=True)
    parent_id = Column(Integer, default=0, comment="父菜单")
    name = Column(String(50), nullable=False, comment="菜单名")
    path = Column(String(100), comment="路由路径")
    icon = Column(String(50), comment="图标")
    sort = Column(Integer, default=0, comment="排序")
    create_time = Column(DateTime, default=datetime.now)


class SysRoleMenu(Base):
    """角色-菜单 关联"""
    __tablename__ = "sys_role_menu"
    id = Column(Integer, primary_key=True, autoincrement=True)
    role_id = Column(Integer, nullable=False)
    menu_id = Column(Integer, nullable=False)


class Category(Base):
    """歌曲分类表"""
    __tablename__ = "tb_category"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), nullable=False, comment="分类名")
    sort = Column(Integer, default=0)
    create_time = Column(DateTime, default=datetime.now)


class Singer(Base):
    """歌手表"""
    __tablename__ = "tb_singer"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), nullable=False, comment="歌手名")
    avatar = Column(String(255), comment="头像")
    gender = Column(String(10), comment="性别")
    region = Column(String(50), comment="地区")
    intro = Column(Text, comment="简介")
    create_time = Column(DateTime, default=datetime.now)


class Song(Base):
    """歌曲表"""
    __tablename__ = "tb_song"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False, comment="歌曲名")
    cover = Column(String(255), comment="封面")
    url = Column(String(255), comment="音频地址")
    singer_id = Column(Integer, ForeignKey("tb_singer.id"), comment="歌手 id")
    category_id = Column(Integer, ForeignKey("tb_category.id"), comment="分类 id")
    lyric = Column(Text, comment="歌词")
    play_count = Column(BigInteger, default=0, comment="播放量")
    duration = Column(String(20), comment="时长")
    create_time = Column(DateTime, default=datetime.now)


class Playlist(Base):
    """歌单表"""
    __tablename__ = "tb_playlist"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False, comment="歌单名")
    cover = Column(String(255), comment="封面")
    description = Column(Text, comment="简介")
    user_id = Column(Integer, ForeignKey("sys_user.id"), comment="创建者")
    play_count = Column(BigInteger, default=0, comment="播放量")
    create_time = Column(DateTime, default=datetime.now)


class PlaylistSong(Base):
    """歌单-歌曲 关联"""
    __tablename__ = "tb_playlist_song"
    id = Column(Integer, primary_key=True, autoincrement=True)
    playlist_id = Column(Integer, nullable=False)
    song_id = Column(Integer, nullable=False)
    create_time = Column(DateTime, default=datetime.now)


class Comment(Base):
    """评论表"""
    __tablename__ = "tb_comment"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("sys_user.id"))
    song_id = Column(Integer, ForeignKey("tb_song.id"))
    content = Column(String(500), nullable=False)
    like_count = Column(Integer, default=0)
    create_time = Column(DateTime, default=datetime.now)


class Collect(Base):
    """收藏表"""
    __tablename__ = "tb_collect"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("sys_user.id"))
    song_id = Column(Integer, ForeignKey("tb_song.id"))
    create_time = Column(DateTime, default=datetime.now)


class CommentLike(Base):
    """评论点赞记录表（防止同一用户重复点赞同一评论）"""
    __tablename__ = "tb_comment_like"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("sys_user.id"), nullable=False)
    comment_id = Column(Integer, ForeignKey("tb_comment.id"), nullable=False)
    create_time = Column(DateTime, default=datetime.now)


class Banner(Base):
    """轮播图表"""
    __tablename__ = "tb_banner"
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(100))
    image = Column(String(255), nullable=False)
    link = Column(String(255), comment="跳转链接")
    sort = Column(Integer, default=0)
    create_time = Column(DateTime, default=datetime.now)
