from conection import ma
from models.pelicula import Pelicula

class PeliculaSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Pelicula
        load_instance = True
        include_fk = True
        include_relationships = True

    director = ma.Nested("DirectorSchema", only=("id", "nombre"))
    generos  = ma.Nested("GeneroSchema", many=True, only=("id", "nombre"))
    actores = ma.Nested("ActorSchema", many=True, only=("id", "nombre"))
