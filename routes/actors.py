

from flask import Blueprint, jsonify

from models.actor import Actor


actor_bp = Blueprint('actor', __name__, url_prefix='/actor')

@actor_bp.route('', methods=['GET'])
def get_actors():
    all_actors = Actor.query.all()
    return jsonify(all_actors)

@actor_bp.route('/<actor_id>', methods=['GET'])
def get_actor(actor_id):
    actor = Actor.query.get(actor_id)
