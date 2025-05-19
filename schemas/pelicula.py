from conection import ma
from models.pelicula import Pelicula
from schemas.director import DirectorSchema
from schemas.genero import GeneroSchema
from schemas.actor import ActorSchema

class PeliculaSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Pelicula
        include_relationships = True
        load_instance = True
        director = ma.Nested(DirectorSchema, only=('id', 'nombre'))
        genero = ma.Nested(GeneroSchema, many=True, only=('id', 'nombre'))
        actor = ma.Nested(ActorSchema, many=True, only=('id', 'nombre'))