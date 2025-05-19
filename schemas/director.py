from conection import ma
from models.director import Director

class DirectorSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Director
        load_instance = True
        include_relationships = True

    peliculas = ma.Nested("PeliculaSchema", many=True, only=("id", "titulo"))
