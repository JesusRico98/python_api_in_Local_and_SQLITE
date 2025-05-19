from conection import db
from models.pelicula_genero import pelicula_genero

class Genero(db.Model):
    __tablename__ = 'genero'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)

    peliculas = db.relationship(
        'Pelicula',
        secondary=pelicula_genero,
        back_populates='generos'
    )
