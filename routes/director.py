from flask import Blueprint, request
from models.director import Director
from conection import db

from schemas.director import DirectorSchema
from utils.responseHandler import handle_response
from marshmallow import ValidationError

# Importar validadores separados
from validation.director import (
    DirectorCreateSchemaValidation,
    DirectorUpdateSchemaValidation
)

director_bp = Blueprint('director', __name__, url_prefix='/director')

# Validadores
create_validation_schema = DirectorCreateSchemaValidation()
update_validation_schema = DirectorUpdateSchemaValidation()

# Serializadores
serialization_schema = DirectorSchema()
serialization_schema_many = DirectorSchema(many=True)


@director_bp.route('', methods=['GET'])
def get_directores():
    directores = Director.query.all()
    data = serialization_schema_many.dump(directores)
    return handle_response(True, "Directores obtenidos correctamente", data)


@director_bp.route('/<int:id>', methods=['GET'])
def get_director(id):
    director = Director.query.get_or_404(id)
    data = serialization_schema.dump(director)
    return handle_response(True, "Director obtenido correctamente", data)


@director_bp.route('', methods=['POST'])
def create_director():
    json_data = request.json
    try:
        datos_validados = create_validation_schema.load(json_data)
        nuevo = Director(**datos_validados)
        db.session.add(nuevo)
        db.session.commit()
        return handle_response(True, "Director creado correctamente", serialization_schema.dump(nuevo))
    except ValidationError as err:
        return handle_response(False, "Error al crear director", err.messages), 400


@director_bp.route('/<int:id>', methods=['PUT'])
def update_director(id):
    director = Director.query.get_or_404(id)
    json_data = request.json
    try:
        datos_validados = update_validation_schema.load(json_data)
        for key, value in datos_validados.items():
            setattr(director, key, value)
        db.session.commit()
        return handle_response(True, "Director actualizado correctamente", serialization_schema.dump(director))
    except ValidationError as err:
        return handle_response(False, "Error al actualizar director", err.messages), 400


@director_bp.route('/<int:id>', methods=['DELETE'])
def delete_director(id):
    director = Director.query.get_or_404(id)
    db.session.delete(director)
    db.session.commit()
    return handle_response(True, "Director eliminado correctamente", None)

# from flask import Blueprint, request
# from models.director import Director
# from conection import db

# from schemas.director import DirectorSchema
# from utils.responseHandler import handle_response
# from marshmallow import ValidationError
# from validation.director import DirectorSchemaValidation

# director_bp = Blueprint('director', __name__, url_prefix='/director')

# validationShema = DirectorSchemaValidation()

# serialization_schema = DirectorSchema()
# serialization_schema_many = DirectorSchema(many=True)

# @director_bp.route('', methods=['GET'])
# def get_directores():
#     directores = Director.query.all()
#     data = serialization_schema_many.dump(directores)
#     return handle_response(True, "Directores obtenidos correctamente", data)

# @director_bp.route('/<int:id>', methods=['GET'])
# def get_director(id):
#     director = Director.query.get_or_404(id)
#     data = serialization_schema.dump(director)
#     return handle_response(True, "Director obtenido correctamente", data)

# @director_bp.route('', methods=['POST'])
# def create_director():
#     json_data = request.json
#     try:
#  # ← Solo validación
#         datosValidados= validationShema.load(json_data)
#         nuevo = Director(**datosValidados)
#         db.session.add(nuevo)
#         db.session.commit()
#         return handle_response(True, "Director creado correctamente", serialization_schema.dump(nuevo))
#     except ValidationError as err:
#         return handle_response(False, "Error al crear director", err.messages), 400

# @director_bp.route('/<int:id>', methods=['PUT'])
# def update_director(id):
#     director = Director.query.get_or_404(id)
#     json_data = request.json
#     try:

#         for key, value in json_data.items():
#             setattr(director, key, value)
#         db.session.commit()
#         return handle_response(True, "Director actualizado correctamente", serialization_schema.dump(director))
#     except ValidationError as err:
#         return handle_response(False, "Error al actualizar director", err.messages), 400

# @director_bp.route('/<int:id>', methods=['DELETE'])
# def delete_director(id):
#     director = Director.query.get_or_404(id)
#     db.session.delete(director)
#     db.session.commit()
#     return handle_response(True, "Director eliminado correctamente", None)

# # from flask import Blueprint, request, jsonify
# # from models.director import Director
# # from conection import db
# # from validation.director_validation import DirectorSchemaValidation
# # from schemas.director import DirectorSchema
# # from utils.responseHandler import handle_response
# # from marshmallow import ValidationError

# # director_bp = Blueprint('director', __name__, url_prefix='/director')
# # # director_schema = DirectorSchemaValidation()
# # # directores_schema = DirectorSchemaValidation(many=True)
# # # director_schema = DirectorSchema()
# # # directores_schema = DirectorSchema(many=True)

# # # Para validar entradas del usuario
# # director_validation_schema = DirectorSchemaValidation()

# # # Para serializar instancias del modelo Director
# # director_schema = DirectorSchema()
# # directores_schema = DirectorSchema(many=True)


# # @director_bp.route('', methods=['GET'])
# # def get_directores():
# #     directores = Director.query.all()
# #     data = directores_schema.dump(directores)
# #     return handle_response(True, "Directores obtenidos correctamente", data)

# # @director_bp.route('/<int:id>', methods=['GET'])
# # def get_director(id):
# #     director = Director.query.get_or_404(id)
# #     data = director_schema.dump(director)
# #     return handle_response(True, "Director obtenido correctamente", data)

# # @director_bp.route('', methods=['POST'])
# # def create_director():
# #     json_data = request.json
# #     try:
# #         datos_validados = director_validation_schema.load(json_data)
        
        
# #         nuevo= Director(**datos_validados)
# #         db.session.add(nuevo)
# #         db.session.commit()
        
        
        
# #         return handle_response(True, "Director creado correctamente", director_schema.dump(nuevo))
# #     except ValidationError as err:
# #         return handle_response(False, "Error al crear director", errors=err.messages, code=400)

# # @director_bp.route('/<int:id>', methods=['PUT'])
# # def update_director(id):
# #     director = Director.query.get_or_404(id)
# #     json_data = request.json
# #     for key, value in json_data.items():
# #         setattr(director, key, value)
# #     db.session.commit()
# #     return handle_response(True, "Director actualizado correctamente", director_schema.dump(director))

# # @director_bp.route('/<int:id>', methods=['DELETE'])
# # def delete_director(id):
# #     director = Director.query.get_or_404(id)
# #     db.session.delete(director)
# #     db.session.commit()
# #     return  handle_response(True, "Director eliminado correctamente", None)