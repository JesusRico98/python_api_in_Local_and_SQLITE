from conection import ma
from models.actor import Actor

class ActorSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Actor
        load_instance = True
        include_relationships = True

    peliculas = ma.Nested("PeliculaSchema", many=True, only=("id", "titulo"))
