from flask import Blueprint, request
from extensions import db
from models.user import User
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/signup", methods=["POST"])
def signup():
    data = request.get_json()

    if User.query.filter_by(username=data.get("username")).first():
        return {"error": "Username already exists"}, 400

    user = User(username=data.get("username"))
    user.set_password(data.get("password"))

    db.session.add(user)
    db.session.commit()

    return {"message": "User created"}, 201


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    user = User.query.filter_by(username=data.get("username")).first()

    if not user or not user.check_password(data.get("password")):
        return {"error": "Invalid credentials"}, 401

    token = create_access_token(identity=user.id)

    return {"token": token}, 200


@auth_bp.route("/me", methods=["GET"])
@jwt_required()
def me():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)

    return {"id": user.id, "username": user.username}, 200