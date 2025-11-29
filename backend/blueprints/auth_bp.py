from flask import Blueprint, request, jsonify
from utils.response import success, error
from extensions import db
from models import User
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token

auth_bp = Blueprint("auth", __name__)

# ---------- REAL SIGNUP ----------
@auth_bp.post("/signup")
def signup():
    data = request.get_json()
    name = data.get("name", "")
    email = data.get("email", "").lower()
    password = data.get("password", "")

    if not email or not password:
        return jsonify(error("Email & password required")), 400

    if User.query.filter_by(email=email).first():
        return jsonify(error("Email already exists")), 400

    user = User(
        name=name,
        email=email,
        password_hash=generate_password_hash(password)
    )
    db.session.add(user)
    db.session.commit()

    token = create_access_token(identity=email)

    return jsonify(success({"token": token, "name": name, "email": email}))


# ---------- REAL LOGIN ----------
@auth_bp.post("/login")
def login():
    data = request.get_json()
    email = data.get("email", "").lower()
    password = data.get("password", "")

    user = User.query.filter_by(email=email).first()
    if not user or not check_password_hash(user.password_hash, password):
        return jsonify(error("Invalid email or password")), 401

    token = create_access_token(identity=email)

    return jsonify(success({"token": token, "name": user.name, "email": email}))


# ---------- AUTO SIGNUP USED BY FRONTEND (KEEP THIS) ----------
@auth_bp.post("/demo_signup")
def demo_signup():
    data = request.get_json()
    email = data.get("email", "").lower()

    # No password needed → auto generate user
    user = User.query.filter_by(email=email).first()
    if not user:
        user = User(
            name="User",
            email=email,
            password_hash=generate_password_hash("demo123")
        )
        db.session.add(user)
        db.session.commit()

    token = create_access_token(identity=email)

    return jsonify(success({"token": token, "name": "User", "email": email}))


# ---------- AUTO LOGIN (OPTIONAL) ----------
@auth_bp.post("/demo_login")
def demo_login():
    data = request.get_json()
    email = data.get("email", "").lower()

    user = User.query.filter_by(email=email).first()
    if not user:
        return jsonify(error("No such demo user")), 400

    token = create_access_token(identity=email)

    return jsonify(success({"token": token, "name": user.name, "email": email}))
