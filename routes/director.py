from flask import Blueprint, request, jsonify
from models.director import Director
from conection import db
from schemas.director import DirectorSchema

directro_bp = Blueprint('director', __name__, url_prefix='/director')
director_schema = DirectorSchema()
directores_schema = DirectorSchema(many=True)

@directro_bp.route('', methods=['GET'])
def get_directores():
    directores = Director.query.all()
    return directores_schema.jsonify({
        "success": True,
        "message": "Directores obtenidos correctamente",
        "data": directores
    })