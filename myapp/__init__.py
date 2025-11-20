from flask import Flask
from .db import init_db


def create_app():
    app = Flask(__name__)
    init_db()

    from .app import main_bp, history_bp, api_bp
    app.register_blueprint(main_bp)
    app.register_blueprint(history_bp)
    app.register_blueprint(api_bp, url_prefix="/api")

    return app

