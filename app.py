from flask import Flask
from conection import db, ma

# Importar todos los modelos primero
from models.pelicula import Pelicula
from models.actor import Actor
from models.director import Director
from models.genero import Genero

# Luego importar las rutas
from routes.actors import actor_bp
from routes.director import director_bp
from routes.genero import genero_bp
from routes.pelicula import pelicula_bp
from utils.error import register_error_handlers

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///peliculas.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


    db.init_app(app)
    ma.init_app(app)
    with app.app_context():
        db.create_all()
    app.register_blueprint(actor_bp)
    app.register_blueprint(director_bp)
    app.register_blueprint(genero_bp)
    app.register_blueprint(pelicula_bp)
    register_error_handlers(app)
    return app