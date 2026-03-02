from flask import Blueprint, request
from models.actor import Actor
from conection import db


from schemas.actor import ActorSchema
from utils.responseHandler import handle_response
from marshmallow import ValidationError

from validation.actor import (
    ActorCreateSchemaValidation,
    ActorUpdateSchemaValidation
)

actor_bp = Blueprint('actor', __name__, url_prefix='/actor')

create_actor_schema = ActorCreateSchemaValidation()
update_actor_schema = ActorUpdateSchemaValidation()

actor_schema = ActorSchema()
actores_schema = ActorSchema(many=True)

@actor_bp.route('', methods=['GET'])
def get_actores():
    actores = Actor.query.all()
    data = actores_schema.dump(actores)
    return handle_response(True, "Actores obtenidos correctamente", data)

@actor_bp.route('/<int:id>', methods=['GET'])
def get_actor(id):
    actor = Actor.query.get_or_404(id)
    data = actor_schema.dump(actor)
    return handle_response(True, "Actor obtenido correctamente", data)

@actor_bp.route('', methods=['POST'])
def create_actor():
    json_data = request.json
    try:
        print("Received data:", json_data)
        datos_validos = create_actor_schema.load(json_data)
        print("Validated data:", datos_validos)
        nuevo= Actor(**datos_validos)
        db.session.add(nuevo)
        db.session.commit()
        return handle_response(True, "Actor creado correctamente", actor_schema.dump(nuevo))
    except ValidationError as err:
        return handle_response(False, "Error al crear actor", err.messages), 400

@actor_bp.route('/<int:id>', methods=['PUT'])
def update_actor(id):
    actor = Actor.query.get_or_404(id)
    json_data = request.json
    try:
        datos_validos = update_actor_schema.load(json_data)
        for key, value in datos_validos.items():
            setattr(actor, key, value)
        db.session.commit()
        return handle_response(True, "Actor actualizado correctamente", actor_schema.dump(actor))
    except ValidationError as err:
        return handle_response(False, "Error al actualizar actor", err.messages), 400

@actor_bp.route('/<int:id>', methods=['DELETE'])
def delete_actor(id):
    actor = Actor.query.get_or_404(id)
    db.session.delete(actor)
    db.session.commit()
    return  handle_response(True, "Actor eliminado correctamente", None)