from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from datetime import timedelta
import os
from pathlib import Path
from sqlalchemy.orm import Session

from .database import engine, get_db, Base
from .models.models import User
from .routers import users, rooms, meetings, frontend
from .auth import authenticate_user, create_access_token, ACCESS_TOKEN_EXPIRE_MINUTES
from .models.schemas import Token

# 创建数据库表
Base.metadata.create_all(bind=engine)

app = FastAPI(title="会议管理系统", description="一个基于FastAPI的会议室预订和管理系统")

# CORS设置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许所有来源
    allow_credentials=True,
    allow_methods=["*"],  # 允许所有方法
    allow_headers=["*"],  # 允许所有头
)

# 获取静态文件目录的绝对路径
BASE_DIR = Path(__file__).resolve().parent.parent
static_dir = str(BASE_DIR / "static")

# 挂载静态文件
app.mount("/static", StaticFiles(directory=static_dir), name="static")

# 添加模板
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

# 包含路由
app.include_router(users.router)
app.include_router(rooms.router)
app.include_router(frontend.router)  # 必须在 meetings.router 之前
app.include_router(meetings.router)

# 登录路由
@app.post("/token", response_model=Token)
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码不正确",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

# 首页路由
@app.get("/")
async def root():
    return {"message": "欢迎使用会议管理系统 API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True) 