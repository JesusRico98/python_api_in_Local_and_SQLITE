from conection import db
from datetime import datetime
from models.pelicula_actor import pelicula_actor

class Actor(db.Model):
    __tablename__ = 'actor'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    edad = db.Column(db.Integer, nullable=False)
    nacionalidad = db.Column(db.String(50), nullable=False)
    fecha_nacimiento = db.Column(db.Date, nullable=False)

    peliculas = db.relationship(
        'Pelicula',
        secondary=pelicula_actor,
        back_populates='actores'
    )
    
    def __init__(self, **kwargs):
        if 'fecha_nacimiento' in kwargs and isinstance(kwargs['fecha_nacimiento'], str):
            kwargs['fecha_nacimiento'] = datetime.strptime(kwargs['fecha_nacimiento'], '%Y-%m-%d').date()
        super(Actor, self).__init__(**kwargs)