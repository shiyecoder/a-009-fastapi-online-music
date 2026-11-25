# -*- coding: utf-8 -*-
"""Pydantic 请求/响应模型"""
from typing import Optional, List
from pydantic import BaseModel


class LoginIn(BaseModel):
    username: str
    password: str


class RegisterIn(BaseModel):
    username: str
    password: str
    nickname: Optional[str] = None


class PageQuery(BaseModel):
    page: int = 1
    pageSize: int = 10
    keyword: Optional[str] = None


class UserIn(BaseModel):
    id: Optional[int] = None
    username: str
    password: Optional[str] = None
    nickname: Optional[str] = None
    avatar: Optional[str] = None
    gender: Optional[str] = "未知"
    birthday: Optional[str] = None
    signature: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    role_id: Optional[int] = 3
    status: Optional[int] = 1


class ProfileIn(BaseModel):
    nickname: Optional[str] = None
    avatar: Optional[str] = None
    gender: Optional[str] = None
    birthday: Optional[str] = None
    signature: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None


class PasswordIn(BaseModel):
    old_password: str
    new_password: str


class RoleIn(BaseModel):
    id: Optional[int] = None
    name: str
    code: str
    remark: Optional[str] = None


class MenuIn(BaseModel):
    id: Optional[int] = None
    parent_id: int = 0
    name: str
    path: Optional[str] = None
    icon: Optional[str] = None
    sort: int = 0


class AssignMenuIn(BaseModel):
    role_id: int
    menu_ids: List[int]


class CategoryIn(BaseModel):
    id: Optional[int] = None
    name: str
    sort: int = 0


class SingerIn(BaseModel):
    id: Optional[int] = None
    name: str
    avatar: Optional[str] = None
    gender: Optional[str] = None
    region: Optional[str] = None
    intro: Optional[str] = None


class SongIn(BaseModel):
    id: Optional[int] = None
    name: str
    cover: Optional[str] = None
    url: Optional[str] = None
    singer_id: Optional[int] = None
    category_id: Optional[int] = None
    lyric: Optional[str] = None
    duration: Optional[str] = None


class PlaylistIn(BaseModel):
    id: Optional[int] = None
    name: str
    cover: Optional[str] = None
    description: Optional[str] = None


class PlaylistSongIn(BaseModel):
    playlist_id: int
    song_id: int


class CommentIn(BaseModel):
    song_id: int
    content: str


class BannerIn(BaseModel):
    id: Optional[int] = None
    title: Optional[str] = None
    image: str
    link: Optional[str] = None
    sort: int = 0
