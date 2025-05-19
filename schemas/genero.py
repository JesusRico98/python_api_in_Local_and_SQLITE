from conection import ma
from models.genero import Genero

class GeneroSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Genero
        load_instance = True
        include_relationships = True

    peliculas = ma.Nested("PeliculaSchema", many=True, only=("id", "titulo"))
