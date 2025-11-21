from app.models.user_model import User
from app.extensions import db
from werkzeug.security import generate_password_hash

def register_user(data):
    try:
        username = data.get("username")
        email = data.get("email")
        password = data.get("password")
        nama_pengguna = data.get("nama_pengguna")
        status = data.get("status")

        if not username or not email or not password or not status:
            return {"message": "Semua field wajib diisi!"}, 400

        # Hash password
        hashed_pw = generate_password_hash(password)

        # Buat user baru
        user = User(
            username=username,
            email=email,
            password=hashed_pw,
            nama_pengguna=nama_pengguna,
            status=status
        )

        db.session.add(user)
        db.session.commit()

        return {"message": "Registrasi berhasil"}, 201

    except Exception as e:
        db.session.rollback()
        return {"message": str(e)}, 500
