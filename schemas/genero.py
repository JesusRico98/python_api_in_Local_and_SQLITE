from conection import ma
from models.genero import Genero
from schemas.pelicula import PeliculaSchema

class GeneroSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Genero
        include_relationships = True
        load_instance = True
        pelicula = ma.Nested(PeliculaSchema, many=True, only=('id', 'nombre'))
        