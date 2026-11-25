# -*- coding: utf-8 -*-
"""FastAPI 应用入口"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from .config import UPLOAD_ROOT, SERVER_HOST, SERVER_PORT
from .api import auth, user, role_menu, music, stats, upload
from .database import Base, engine
from . import models  # noqa: F401  确保 ORM 模型被加载

app = FastAPI(title="在线音乐网站 API", version="1.0.0")

# 自动创建尚不存在的表（针对新增表如 tb_comment_like，已存在表不会被修改）
Base.metadata.create_all(bind=engine)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 静态文件（上传资源）
app.mount("/uploads", StaticFiles(directory=UPLOAD_ROOT), name="uploads")

# 路由
app.include_router(auth.router)
app.include_router(upload.router)
app.include_router(user.router)
app.include_router(role_menu.router)
app.include_router(music.router)
app.include_router(stats.router)


@app.get("/")
def root():
    return {"msg": "在线音乐网站 API 运行中", "docs": "/docs"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host=SERVER_HOST, port=SERVER_PORT, reload=False)
