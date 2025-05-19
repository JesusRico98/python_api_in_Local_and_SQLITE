from datetime import datetime
from conection import db

class Director(db.Model):
    __tablename__ = 'director'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    edad = db.Column(db.Integer, nullable=False)
    nacionalidad = db.Column(db.String(50), nullable=False)
    fecha_nacimiento = db.Column(db.Date, nullable=False)

    peliculas = db.relationship('Pelicula', backref='director', lazy=True)
    
    def __init__(self, **kwargs):
        if 'fecha_nacimiento' in kwargs and isinstance(kwargs['fecha_nacimiento'], str):
            kwargs['fecha_nacimiento'] = datetime.strptime(kwargs['fecha_nacimiento'], '%Y-%m-%d').date()
        super(Director, self).__init__(**kwargs)