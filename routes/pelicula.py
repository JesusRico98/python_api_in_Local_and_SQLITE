from flask import Blueprint, request, jsonify
from models.director import Director
from models.pelicula import Pelicula
from models.actor import Actor
from models.genero import Genero
from conection import db
from schemas.pelicula import PeliculaSchema
from utils.responseHandler import handle_response
from marshmallow import ValidationError

from validation.pelicula import (
    PeliculaCreateSchemaValidation,
    PeliculaUpdateSchemaValidation
)

pelicula_bp = Blueprint('pelicula', __name__, url_prefix='/pelicula')
create_validation_schema = PeliculaCreateSchemaValidation()
update_validation_schema = PeliculaUpdateSchemaValidation()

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
    try:
        datos_validados = create_validation_schema.load(json_data)

        # Extraemos IDs y eliminamos de dict para no romper el constructor
        actores_ids = datos_validados.pop('actores', [])
        generos_ids = datos_validados.pop('generos', [])
        director_id = datos_validados.pop('director_id')

        # Creamos el objeto Pelicula con datos básicos
        nueva_pelicula = Pelicula(**datos_validados)
        nueva_pelicula.director_id = director_id

        # Obtenemos actores y los asignamos
        if actores_ids:
            actores = Actor.query.filter(Actor.id.in_(actores_ids)).all()
            nueva_pelicula.actores = actores

        # Obtenemos géneros y los asignamos
        if generos_ids:
            generos = Genero.query.filter(Genero.id.in_(generos_ids)).all()
            nueva_pelicula.generos = generos

        # Guardamos en base de datos
        db.session.add(nueva_pelicula)
        db.session.commit()

        return handle_response(True, "Película creada correctamente", pelicula_schema.dump(nueva_pelicula))

    except ValidationError as err:
        return handle_response(False, "Error al crear película", err.messages), 400

@pelicula_bp.route('/<int:id>', methods=['PUT'])
def update_pelicula(id):
    pelicula = Pelicula.query.get_or_404(id)
    json_data = request.json

    try:
        datos_validados = update_validation_schema.load(json_data)

        # Relaciones
        if 'director_id' in datos_validados:
            director = Director.query.get(datos_validados['director_id'])
            if not director:
                return handle_response(False, "El director no existe", None), 400
            pelicula.director_id = director.id

        if 'actores' in datos_validados:
            actores_ids = datos_validados['actores']
            actores = Actor.query.filter(Actor.id.in_(actores_ids)).all()
            if len(actores) != len(actores_ids):
                return handle_response(False, "Uno o más actores no existen", None), 400
            pelicula.actores = actores

        if 'generos' in datos_validados:
            generos_ids = datos_validados['generos']
            generos = Genero.query.filter(Genero.id.in_(generos_ids)).all()
            if len(generos) != len(generos_ids):
                return handle_response(False, "Uno o más géneros no existen", None), 400
            pelicula.generos = generos

        # Campos simples
        for key, value in datos_validados.items():
            if key not in ['director_id', 'actores', 'generos']:
                setattr(pelicula, key, value)

        db.session.commit()
        return handle_response(True, "Película actualizada correctamente", pelicula_schema.dump(pelicula))

    except ValidationError as err:
        return handle_response(False, "Error al actualizar película", err.messages), 400

@pelicula_bp.route('/<int:id>', methods=['DELETE'])
def delete_pelicula(id):
    pelicula = Pelicula.query.get_or_404(id)
    db.session.delete(pelicula)
    db.session.commit()
    return  handle_response(True, "Película eliminada correctamente", None)