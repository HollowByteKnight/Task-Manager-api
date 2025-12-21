from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.extensions import db
from app.models import Task

bp = Blueprint("tasks", __name__)


@bp.post("")
@jwt_required()
def create_task():
    data = request.get_json() or {}

    title = data.get("title")
    description = data.get("description")

    if not title:
        return {"message": "title is required"}, 400

    user_id = int(get_jwt_identity())

    task = Task(
        title=title,
        description=description,
        user_id=user_id
    )

    db.session.add(task)
    db.session.commit()

    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "is_completed": task.is_completed
    }, 201


@bp.get("")
@jwt_required()
def list_tasks():
    user_id = int(get_jwt_identity())

    tasks = Task.query.filter_by(user_id=user_id).all()

    return [
        {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "is_completed": task.is_completed
        }
        for task in tasks
    ], 200


@bp.get("/<int:task_id>")
@jwt_required()
def get_task(task_id):
    user_id = int(get_jwt_identity())

    task = Task.query.filter_by(id=task_id, user_id=user_id).first()

    if task is None:
        return {"message": "task not found"}, 404

    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "is_completed": task.is_completed
    }, 200


@bp.put("/<int:task_id>")
@jwt_required()
def update_task(task_id):
    user_id = int(get_jwt_identity())
    data = request.get_json() or {}

    task = Task.query.filter_by(id=task_id, user_id=user_id).first()

    if task is None:
        return {"message": "task not found"}, 404

    if "title" in data:
        task.title = data["title"]

    if "description" in data:
        task.description = data["description"]

    if "is_completed" in data:
        task.is_completed = bool(data["is_completed"])

    db.session.commit()

    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "is_completed": task.is_completed
    }, 200


@bp.delete("/<int:task_id>")
@jwt_required()
def delete_task(task_id):
    user_id = int(get_jwt_identity())

    task = Task.query.filter_by(id=task_id, user_id=user_id).first()

    if task is None:
        return {"message": "task not found"}, 404

    db.session.delete(task)
    db.session.commit()

    return {"message": "task deleted"}, 200
