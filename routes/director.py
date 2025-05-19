from flask import Blueprint, request, jsonify
from models.director import Director
from conection import db
from schemas.director import DirectorSchema

directro_bp = Blueprint('director', __name__, url_prefix='/director')
director_schema = DirectorSchema()
directores_schema = DirectorSchema(many=True)

