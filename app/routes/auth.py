from flask import Blueprint, request
from flask_jwt_extended import create_access_token
from sqlalchemy.exc import IntegrityError



from app.extensions import db
from app.models import User

bp = Blueprint("auth", __name__)

@bp.post("/register")
def register():
    data = request.get_json() or {}

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return{"message":"email and password are required"}
    
    user = User(email=email)
    user.set_password(password)

    db.session.add(user)
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return {"message": "email already existed"}, 400
    return{"message":"user registered successfully"},201

@bp.post("/login")
def login():
    data = request.get_json() or {}

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return {"message":"email and password are required "}
    
    user = User.query.filter_by(email=email).first()

    if user is None or not user.check_password(password):
        return {"message": "invalid credentials"},401
    
    access_token = create_access_token(identity =str( user.id))

    return{
        "access_token":access_token,
        "token_type": "bearer"
    },200