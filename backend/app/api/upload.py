# -*- coding: utf-8 -*-
"""文件上传接口"""
import os
import uuid
from fastapi import APIRouter, UploadFile, File, Query
from .. import deps
from ..config import UPLOAD_DIRS

router = APIRouter(prefix="/api/upload", tags=["上传"])


@router.post("")
async def upload(type: str = Query("cover"), file: UploadFile = File(...)):
    """统一上传：type=avatar|cover|audio|banner"""
    if type not in UPLOAD_DIRS:
        return deps.fail("非法上传类型")
    ext = os.path.splitext(file.filename)[-1].lower() or ".png"
    filename = f"{uuid.uuid4().hex}{ext}"
    save_path = os.path.join(UPLOAD_DIRS[type], filename)
    content = await file.read()
    with open(save_path, "wb") as f:
        f.write(content)
    # 返回访问 URL
    url = f"/uploads/{type}/{filename}"
    return deps.ok({"url": url, "name": file.filename})
