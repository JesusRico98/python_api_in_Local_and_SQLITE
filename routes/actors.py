from flask import Blueprint, request, jsonify
from models.actor import Actor
from conection import db
from schemas.actor import ActorSchema
from utils.responseHandler import handle_response

actor_bp = Blueprint('actor', __name__, url_prefix='/actor')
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
    nuevo= Actor(**json_data)
    db.session.add(nuevo)
    db.session.commit()
    return handle_response(True, "Actor creado correctamente", actor_schema.dump(nuevo))

@actor_bp.route('/<int:id>', methods=['PUT'])
def update_actor(id):
    actor = Actor.query.get_or_404(id)
    json_data = request.json
    for key, value in json_data.items():
        setattr(actor, key, value)
    db.session.commit()
    return handle_response(True, "Actor actualizado correctamente", actor_schema.dump(actor))

@actor_bp.route('/<int:id>', methods=['DELETE'])
def delete_actor(id):
    actor = Actor.query.get_or_404(id)
    db.session.delete(actor)
    db.session.commit()
    return  handle_response(True, "Actor eliminado correctamente", None)