from flask import Flask
from routes.actors import actor_bp
from routes.error import register_error_handlers
from conection import db

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///example.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.app = app
    db.init_app(app)
    db.create_all()

    app.register_blueprint(actor_bp)
    register_error_handlers(app)
    return app