from conection import db

pelicula_actor = db.Table('pelicula_actor', 
                           db.Column('pelicula_id', db.Integer, db.ForeignKey('pelicula.id'), primary_key=True),
                           db.Column('actor_id', db.Integer, db.ForeignKey('actore.id'), primary_key=True)
                           )