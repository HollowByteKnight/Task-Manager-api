[![CI](https://github.com/HollowByteKnight/Task-Manager-Api/actions/workflows/ci.yml/badge.svg)](https://github.com/HollowByteKnight/Task-Manager-Api/actions)

# Task Manager API | 任务管理 API

A production-style **RESTful Task Management API** built with Flask, PostgreSQL, Docker, and JWT.  
一个使用 Flask、PostgreSQL、Docker 和 JWT 构建的**生产级任务管理 API 项目**。
---

## 🚀 Highlights | 项目亮点

- JWT-based authentication and protected routes  
  使用 JWT 实现用户身份验证与受保护接口

- Per-user task authorization  
  实现用户级别的数据隔离，用户只能访问自己的任务

- RESTful task CRUD APIs  
  任务的增删改查接口符合 REST 设计规范

- PostgreSQL persistence with migrations  
  使用 PostgreSQL 存储数据，支持数据库迁移

- Dockerized local development  
  提供 Docker Compose 本地一键运行环境

- Automated tests with coverage  
  配备测试代码与覆盖率报告，提升代码质量

- CI-ready with GitHub Actions  
  支持自动化测试工作流，可展示 Badge

---

## ⚡ Quick Start (Docker) | 快速开始（推荐）

### 1️⃣ Build & Run | 构建并运行

```bash
docker compose up --build
```

Services started:  
服务启动后包含：

- Flask API: http://localhost:5001
- PostgreSQL database: localhost:5432

### 🐳 离线 Docker 镜像包

如果你无法构建镜像，可以使用我打包好的 `.tar` 文件：

[📦 下载镜像：task-manager-api.tar](https://github.com/HollowByteKnight/Task-Manager-Api/releases/tag/v1.0.0)

加载镜像后运行：

```bash
docker load < task-manager-api.tar
docker compose up


---

### 2️⃣ Health Check | 健康检查

```bash
curl http://localhost:5001/health
```

Expected response:  
预期返回：

```json
{"status": "ok"}
```

---

## 🔐 Authentication | 用户认证

### Register | 注册

**POST** `/api/auth/register`

```json
{
  "email": "test@test.com",
  "password": "123456"
}
```

### Login | 登录

**POST** `/api/auth/login`

```json
{
  "email": "test@test.com",
  "password": "123456"
}
```

Response | 响应：

```json
{
  "access_token": "<JWT_TOKEN>",
  "token_type": "bearer"
}
```

Add this to request headers | 发送请求时需添加 Header：

```
Authorization: Bearer <JWT_TOKEN>
```

---

## ✅ Task APIs (JWT Required) | 任务接口（需登录）

- `GET /api/tasks` — List current user's tasks | 查看当前用户所有任务
- `POST /api/tasks` — Create a task | 创建任务
- `GET /api/tasks/<id>` — Retrieve a task | 获取某个任务详情
- `PUT /api/tasks/<id>` — Update a task | 更新任务
- `DELETE /api/tasks/<id>` — Delete a task | 删除任务

Authorization is strictly enforced.  
系统严格限制用户只能访问属于自己的任务。

---

## 🧪 Testing | 自动化测试

Run tests inside Docker:  
在 Docker 容器中运行测试：

```bash
docker compose exec api pytest -q --cov=app
```

Coverage includes:  
覆盖测试内容包括：

- Authentication flow | 登录注册流程
- Task ownership rules | 任务所属用户验证
- CRUD logic correctness | 增删改查逻辑验证

---

## 🔍 Design Notes | 设计说明

- Passwords are securely hashed using Werkzeug  
  使用 Werkzeug 安全加密用户密码

- JWT identity is derived from user ID  
  登录身份通过用户 ID 表示

- Route-level protection using decorators  
  使用装饰器对接口进行权限控制

- Clean separation via Flask Blueprints  
  使用 Flask 蓝图组织代码结构清晰

- Tests guard against cross-user access  
  测试确保用户间任务不可访问

---

## 📌 Possible Improvements | 后续可扩展点

- ✅ Refresh token support | 支持刷新 Token 机制
- ✅ Pagination & filtering | 支持分页和筛选任务
- ✅ Role-based access (RBAC) | 添加角色权限控制
- ✅ OpenAPI / Swagger Docs | 集成 Swagger 接口文档
- ✅ Cloud deployment | 部署至 Render / GCP / AWS 等平台
