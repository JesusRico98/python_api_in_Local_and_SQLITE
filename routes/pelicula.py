from flask import Blueprint, request, jsonify
from models.pelicula import Pelicula
from conection import db
from schemas.pelicula import PeliculaSchema
from utils.responseHandler import handle_response

pelicula_bp = Blueprint('pelicula', __name__, url_prefix='/pelicula')
pelicula_schema = PeliculaSchema()
peliculas_schema = PeliculaSchema(many=True)

@pelicula_bp.route('', methods=['GET'])
def get_peliculas():
    peliculas = Pelicula.query.all()
    data = peliculas_schema.dump(peliculas)
    return handle_response(True, "Películas obtenidas correctamente", data)

@pelicula_bp.route('/<int:id>', methods=['GET'])
def get_pelicula(id):
    pelicula = Pelicula.query.get_or_404(id)
    data = pelicula_schema.dump(pelicula)
    return handle_response(True, "Película obtenida correctamente", data)

@pelicula_bp.route('', methods=['POST'])
def create_pelicula():
    json_data = request.json
    nuevo= Pelicula(**json_data)
    db.session.add(nuevo)
    db.session.commit()
    return handle_response(True, "Película creada correctamente", pelicula_schema.dump(nuevo))

@pelicula_bp.route('/<int:id>', methods=['PUT'])
def update_pelicula(id):
    pelicula = Pelicula.query.get_or_404(id)
    json_data = request.json
    for key, value in json_data.items():
        setattr(pelicula, key, value)
    db.session.commit()
    return handle_response(True, "Película actualizada correctamente", pelicula_schema.dump(pelicula))

@pelicula_bp.route('/<int:id>', methods=['DELETE'])
def delete_pelicula(id):
    pelicula = Pelicula.query.get_or_404(id)
    db.session.delete(pelicula)
    db.session.commit()
    return  handle_response(True, "Película eliminada correctamente", None)