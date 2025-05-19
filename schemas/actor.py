from conection import ma
from models.actor import Actor
from schemas.pelicula import PeliculaSchema

class ActorSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Actor
        include_relationships = True
        load_instance = True
        pelicula = ma.Nested(PeliculaSchema, many=True, only=('id', 'nombre'))