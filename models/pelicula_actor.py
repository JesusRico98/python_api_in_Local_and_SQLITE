from conection import db

pelicula_actor = db.Table(
    'pelicula_actor',
    db.Column('id_pelicula', db.Integer, db.ForeignKey('pelicula.id'), primary_key=True),
    db.Column('id_actor', db.Integer, db.ForeignKey('actor.id'), primary_key=True)
)
