from flask import Blueprint, request, jsonify
from models.director import Director
from conection import db
from schemas.director import DirectorSchema
from utils.responseHandler import handle_response

director_bp = Blueprint('director', __name__, url_prefix='/director')
director_schema = DirectorSchema()
directores_schema = DirectorSchema(many=True)

@director_bp.route('', methods=['GET'])
def get_directores():
    directores = Director.query.all()
    data = directores_schema.dump(directores)
    return handle_response(True, "Directores obtenidos correctamente", data)

@director_bp.route('/<int:id>', methods=['GET'])
def get_director(id):
    director = Director.query.get_or_404(id)
    data = director_schema.dump(director)
    return handle_response(True, "Director obtenido correctamente", data)

@director_bp.route('', methods=['POST'])
def create_director():
    json_data = request.json
    nuevo= Director(**json_data)
    db.session.add(nuevo)
    db.session.commit()
    return handle_response(True, "Director creado correctamente", director_schema.dump(nuevo))

@director_bp.route('/<int:id>', methods=['PUT'])
def update_director(id):
    director = Director.query.get_or_404(id)
    json_data = request.json
    for key, value in json_data.items():
        setattr(director, key, value)
    db.session.commit()
    return handle_response(True, "Director actualizado correctamente", director_schema.dump(director))

@director_bp.route('/<int:id>', methods=['DELETE'])
def delete_director(id):
    director = Director.query.get_or_404(id)
    db.session.delete(director)
    db.session.commit()
    return  handle_response(True, "Director eliminado correctamente", None)