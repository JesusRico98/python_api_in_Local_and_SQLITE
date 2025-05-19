from conection import db

class Pelicula(db.Model):
    __tablename__ = 'pelicula'
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    anio = db.Column(db.Integer, nullable=False)
    clasificacion = db.Column(db.String(50), nullable=False)
    duracion = db.Column(db.Integer, nullable=False)
    idioma = db.Column(db.String(50), nullable=False)
    poster = db.Column(db.String(200), nullable=False)

    director_id = db.Column(db.Integer, db.ForeignKey('director.id'), nullable=False)
    generos = db.relationship('Genero', secondary='pelicula_genero', back_populates='peliculas')
    actores = db.relationship('Actor', secondary='pelicula_actor', back_populates='peliculas')
