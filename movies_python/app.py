from flask import Flask
from controllers.usuario_controller import usuario_bp
from controllers.pelicula_controller import pelicula_bp

app = Flask(__name__)

app.secret_key = "clave_secreta_peliculas"

app.register_blueprint(usuario_bp)
app.register_blueprint(pelicula_bp)

if __name__ == "__main__":
    app.run(debug=True)