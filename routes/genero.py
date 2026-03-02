from flask import Blueprint, request, jsonify
from models.genero import Genero
from conection import db
from schemas.genero import GeneroSchema
from utils.responseHandler import handle_response

from validation.genero import(GeneroCreateSchemaValidation, GeneroUpdateSchemaValidation)
from marshmallow import ValidationError

genero_bp = Blueprint('genero', __name__, url_prefix='/genero')

create_genero_schema = GeneroCreateSchemaValidation()
update_genero_schema = GeneroUpdateSchemaValidation()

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
    try:
        datos_validos = create_genero_schema.load(json_data)
        nuevo= Genero(**datos_validos)
        db.session.add(nuevo)
        db.session.commit()
        return handle_response(True, "Género creado correctamente", genero_schema.dump(nuevo))
    except ValidationError as err:
        return handle_response(False, "Error al crear género", err.messages), 400

@genero_bp.route('/<int:id>', methods=['PUT'])
def update_genero(id):
    genero = Genero.query.get_or_404(id)
    json_data = request.json
    try:
        datos_validos = update_genero_schema.load(json_data)
        for key, value in datos_validos.items():
            setattr(genero, key, value)
        db.session.commit()
        return handle_response(True, "Género actualizado correctamente", genero_schema.dump(genero))
    except ValidationError as err:
        return handle_response(False, "Error al actualizar género", err.messages), 400

@genero_bp.route('/<int:id>', methods=['DELETE'])
def delete_genero(id):
    genero = Genero.query.get_or_404(id)
    db.session.delete(genero)
    db.session.commit()
    return  handle_response(True, "Género eliminado correctamente", None)