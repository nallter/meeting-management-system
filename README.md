# 会议室预约管理系统

基于 FastAPI、SQLAlchemy、SQLite 的会议室预约课程项目，配套 Jinja2、Bootstrap 和 JavaScript 页面。

## 功能与结构

- 用户注册、JWT 登录，以及普通用户/管理员权限处理。
- 会议室信息维护、预约创建与管理、时间冲突检测。
- 用户仪表盘、个人会议列表，以及 FastAPI 自动生成的接口文档。

| 目录 | 职责 |
| --- | --- |
| `app/auth.py` | 密码校验、Token、身份依赖 |
| `app/routers/` | 用户、会议室、会议与页面路由 |
| `app/models/` | ORM 实体与请求/响应模型 |
| `templates/`、`static/` | 页面与浏览器交互 |

## 本地运行

推荐 Python 3.11/3.12，在仓库根目录操作：

```powershell
python -m pip install -r requirements.txt
$env:SECRET_KEY = (python -c "import secrets; print(secrets.token_hex(32))")
python init_db.py
python main.py
```

访问 http://localhost:8000 和 http://localhost:8000/docs。

初始化脚本使用虚构演示会议室，创建 `admin/admin123` 与 `test/test123` 演示账号。仅限本地测试，不能将这些默认账号直接用于公开服务。也可以参考 `.env.example` 创建自己的 `.env`；它不会被 Git 跟踪。

## 展示边界

适合展示用户—权限—预约—持久化的完整业务流程。时间冲突判断不等于经过高并发压力验证的预约锁机制；当前版本未做生产部署认证。原始业务数据库、个人环境变量和虚拟环境未提交。验证范围见 `VERIFICATION.md`。
