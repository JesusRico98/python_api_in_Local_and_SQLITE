from app import create_app
from models.actor import Actor
from models.pelicula import Pelicula
from models.director import Director
from models.genero import Genero
from models.pelicula_actor import pelicula_actor

app = create_app()



if __name__ == '__main__':
    app.run(debug=True)