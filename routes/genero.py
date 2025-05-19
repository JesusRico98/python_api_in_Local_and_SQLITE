from flask import Blueprint, request, jsonify
from models.genero import Genero
from conection import db
from schemas.genero import GeneroSchema
from utils.responseHandler import handle_response

genero_bp = Blueprint('genero', __name__, url_prefix='/genero')
genero_schema = GeneroSchema()
generos_schema = GeneroSchema(many=True)

@genero_bp.route('', methods=['GET'])
def get_generos():
    generos = Genero.query.all()
    data = generos_schema.dump(generos)
    return handle_response(True, "Géneros obtenidos correctamente", data)

@genero_bp.route('/<int:id>', methods=['GET'])
def get_genero(id):
    genero = Genero.query.get_or_404(id)
    data = genero_schema.dump(genero)
    return handle_response(True, "Género obtenido correctamente", data)

@genero_bp.route('', methods=['POST'])
def create_genero():
    json_data = request.json
    nuevo= Genero(**json_data)
    db.session.add(nuevo)
    db.session.commit()
    return handle_response(True, "Género creado correctamente", genero_schema.dump(nuevo))

@genero_bp.route('/<int:id>', methods=['PUT'])
def update_genero(id):
    genero = Genero.query.get_or_404(id)
    json_data = request.json
    for key, value in json_data.items():
        setattr(genero, key, value)
    db.session.commit()
    return handle_response(True, "Género actualizado correctamente", genero_schema.dump(genero))

@genero_bp.route('/<int:id>', methods=['DELETE'])
def delete_genero(id):
    genero = Genero.query.get_or_404(id)
    db.session.delete(genero)
    db.session.commit()
    return  handle_response(True, "Género eliminado correctamente", None)