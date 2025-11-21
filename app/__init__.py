from flask import Flask
from flask_cors import CORS
from app.extensions import db
from app.routes.auth_routes import auth_bp

def create_app():
    app = Flask(__name__)

    # Konfigurasi database
    app.config['SQLALCHEMY_DATABASE_URI'] = "mysql+pymysql://root:@localhost/imunku"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Init DB
    db.init_app(app)

    # CORS (izin frontend React)
    CORS(app)

    # Register routes
    app.register_blueprint(auth_bp, url_prefix="/api")

    return app
