from flask import Blueprint, request
from app.controllers.auth_controller import register_user

auth_bp = Blueprint("auth_bp", __name__)

@auth_bp.post("/register")
def register():
    data = request.get_json()
    return register_user(data)
