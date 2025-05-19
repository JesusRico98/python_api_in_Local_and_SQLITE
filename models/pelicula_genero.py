from conection import db

pelicula_genero = db.Table(
    'pelicula_genero',
    db.Column('id_pelicula', db.Integer, db.ForeignKey('pelicula.id'), primary_key=True),
    db.Column('id_genero', db.Integer, db.ForeignKey('genero.id'), primary_key=True)
)
