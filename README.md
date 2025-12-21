![CI](https://github.com/HollowByteKnight/Task-Manager-Api/actions/workflows/ci.yml/badge.svg)

# Task Manager API

A production-style **RESTful Task Management API** built with **Flask**, **PostgreSQL**, **JWT authentication**, **Docker Compose**, and **pytest**.

This project is designed as a **backend portfolio project for internship applications**, demonstrating real-world backend engineering practices such as authentication, authorization, database modeling, containerization, and automated testing.

---

## 🚀 Highlights

- JWT-based authentication and protected routes
- Per-user authorization (users can only access their own tasks)
- RESTful task CRUD APIs
- PostgreSQL persistence with migrations
- Dockerized local development
- Automated tests with high coverage
- CI-ready (GitHub Actions)

---

## 🛠 Tech Stack

- **Language:** Python 3.11
- **Framework:** Flask
- **Database:** PostgreSQL (SQLAlchemy ORM)
- **Authentication:** JWT (flask-jwt-extended)
- **Migrations:** Flask-Migrate (Alembic)
- **Containerization:** Docker, Docker Compose
- **Testing:** pytest, pytest-cov

---

## 📁 Project Structure

```text
task-manager-api/
├── app/
│   ├── __init__.py        # App factory & blueprint registration
│   ├── config.py          # Configuration
│   ├── extensions.py      # DB, JWT, Migrate instances
│   ├── models.py          # User & Task models
│   └── routes/
│       ├── auth.py        # Auth endpoints
│       └── tasks.py       # Task CRUD endpoints
├── migrations/            # Alembic migrations
├── tests/                 # pytest test cases
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## ⚡ Quick Start (Docker)

### 1️⃣ Build & Run

```bash
docker compose up --build
```

Services started:

- Flask API: http://localhost:5001
- PostgreSQL database

### 2️⃣ Health Check

```bash
curl http://localhost:5001/health
```

Expected response:

```json
{"status": "ok"}
```

---

## 🔐 Authentication

### Register

**POST** `/api/auth/register`

```json
{
  "email": "test@test.com",
  "password": "123456"
}
```

### Login

**POST** `/api/auth/login`

Response:

```json
{
  "access_token": "<JWT_TOKEN>",
  "token_type": "bearer"
}
```

All protected endpoints require this header:

```
Authorization: Bearer <JWT_TOKEN>
```

---

## ✅ Task APIs (JWT Required)

- **GET** `/api/tasks` — List current user's tasks
- **POST** `/api/tasks` — Create a task
- **GET** `/api/tasks/<id>` — Retrieve a task
- **PUT** `/api/tasks/<id>` — Update a task
- **DELETE** `/api/tasks/<id>` — Delete a task

> Strict authorization is enforced: users cannot access or modify tasks owned by others.

---

## 🧪 Testing

Run tests inside Docker:

```bash
docker compose exec api pytest -q --cov=app
```

Coverage focuses on:

- Authentication flow
- Task ownership enforcement
- CRUD behavior

---

## 🔍 Design Notes

- Passwords are securely hashed using Werkzeug
- JWT identity is derived from authenticated user context
- Authorization checks are enforced at the route level
- Clean separation of concerns using Flask Blueprints
- Tests prevent cross-user data access regressions

---

## 📌 Possible Improvements

- Refresh token support
- Pagination and filtering for task lists
- Role-based access control (RBAC)
- OpenAPI / Swagger documentation
- Cloud deployment (AWS / GCP / Render)