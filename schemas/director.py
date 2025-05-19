from conection import ma
from models.director import Director
from schemas.pelicula import PeliculaSchema

class DirectorSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Director
        include_relationships = True
        load_instance = True
        pelicula = ma.Nested(PeliculaSchema, many=True, only=('id', 'nombre'))