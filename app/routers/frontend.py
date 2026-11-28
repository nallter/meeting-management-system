from fastapi import APIRouter, Request, Depends, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import os
from pathlib import Path

from ..auth import get_current_active_user
from ..models.models import User as UserModel

# 获取模板目录的绝对路径
BASE_DIR = Path(__file__).resolve().parent.parent.parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

router = APIRouter(tags=["frontend"])

@router.get("/", response_class=HTMLResponse)
async def root(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@router.get("/login", response_class=HTMLResponse)
async def login(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@router.get("/register", response_class=HTMLResponse)
async def register(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})

@router.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request):
    user = None
    is_admin = False
    try:
        from fastapi import Header
        from ..auth import get_current_active_user
        from fastapi import Depends
        # 尝试获取用户信息（如果有token）
        # 这里实际生产环境应通过session/cookie或前端js判断
    except Exception:
        pass
    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "is_admin": is_admin
    })

@router.get("/meetings", response_class=HTMLResponse)
async def meetings(request: Request):
    return templates.TemplateResponse("meetings.html", {
        "request": request,
        "is_admin": False
    })

@router.get("/my-meetings", response_class=HTMLResponse)
async def my_meetings(request: Request):
    return templates.TemplateResponse("my_meetings.html", {
        "request": request,
        "is_admin": False
    })

@router.get("/meetings/create", response_class=HTMLResponse)
async def create_meeting(request: Request):
    return templates.TemplateResponse("create_meeting.html", {
        "request": request,
        "is_admin": False
    })

@router.get("/meetings/{meeting_id}", response_class=HTMLResponse)
async def meeting_detail(request: Request, meeting_id: int):
    return templates.TemplateResponse("meeting_detail.html", {
        "request": request,
        "meeting_id": meeting_id,
        "is_admin": False
    })

@router.get("/rooms", response_class=HTMLResponse)
async def rooms(request: Request):
    return templates.TemplateResponse("rooms.html", {
        "request": request,
        "is_admin": False
    })

@router.get("/rooms/create", response_class=HTMLResponse)
async def create_room(request: Request):
    return templates.TemplateResponse("room_create.html", {
        "request": request,
        "is_admin": True
    })

@router.get("/rooms/{room_id}", response_class=HTMLResponse)
async def room_detail(request: Request, room_id: int):
    return templates.TemplateResponse("room_detail.html", {
        "request": request,
        "room_id": room_id,
        "is_admin": False
    })

@router.get("/rooms/{room_id}/edit", response_class=HTMLResponse)
async def room_edit(request: Request, room_id: int):
    return templates.TemplateResponse("room_edit.html", {
        "request": request,
        "room_id": room_id,
        "is_admin": True
    })

@router.get("/profile", response_class=HTMLResponse)
async def profile(request: Request):
    return templates.TemplateResponse("profile.html", {
        "request": request,
        "is_admin": False
    })

@router.get("/settings", response_class=HTMLResponse)
async def settings(request: Request):
    return templates.TemplateResponse("settings.html", {
        "request": request,
        "is_admin": False
    }) 