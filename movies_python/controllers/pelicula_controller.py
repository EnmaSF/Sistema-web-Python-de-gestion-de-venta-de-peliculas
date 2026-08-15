import os
from flask import Blueprint, render_template, request, redirect, session
from werkzeug.utils import secure_filename
from models.pelicula_model import PeliculaModel
from config.db import conectar

pelicula_bp = Blueprint("pelicula_bp", __name__)

CARPETA_IMAGENES = os.path.join('static', 'img')

def obtener_nombre_completo_usuario(username):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT nombre FROM usuario WHERE username = %s", (username,))
    usuario = cursor.fetchone()
    cursor.close()
    conexion.close()
    return usuario[0] if usuario else username

# Listar Películas
@pelicula_bp.route("/inicio")
def inicio():
    if "username" not in session:
        return redirect("/")
        
    peliculas = PeliculaModel.mostrar()
    nombre_completo = obtener_nombre_completo_usuario(session["username"])
    return render_template("inicio.html", peliculas=peliculas, usuario_nombre=nombre_completo)

# Agregar Película
@pelicula_bp.route("/agregar", methods=["GET", "POST"])
def agregar():
    if "username" not in session:
        return redirect("/")

    if request.method == "POST":
        nombre = request.form["nombre"]
        duracion = request.form["duracion"]
        genero = request.form["genero"]
        precio = request.form["precio"]
        
        archivo = request.files["imagen"]
        
        if archivo and archivo.filename != "":

            nombre_archivo = secure_filename(archivo.filename)

            ruta_guardado = os.path.join(CARPETA_IMAGENES, nombre_archivo)

            archivo.save(ruta_guardado)
            
            ruta_bd = f"/static/img/{nombre_archivo}"
        else:
            ruta_bd = "/static/img/logo.png"
        
        PeliculaModel.insertar(nombre, duracion, genero, precio, ruta_bd)
        return redirect("/inicio")
        
    return render_template("añadir.html")

@pelicula_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    if "username" not in session:
        return redirect("/")

    pelicula = PeliculaModel.obtener(id)
    
    if request.method == "POST":
        nombre = request.form["nombre"]
        duracion = request.form["duracion"]
        genero = request.form["genero"]
        precio = request.form["precio"]
        
        archivo = request.files["imagen"]
        
        if archivo and archivo.filename != "":
            nombre_archivo = secure_filename(archivo.filename)
            ruta_guardado = os.path.join(CARPETA_IMAGENES, nombre_archivo)
            archivo.save(ruta_guardado)
            ruta_bd = f"/static/img/{nombre_archivo}"
        else:
            ruta_bd = pelicula[5]
        
        PeliculaModel.actualizar(id, nombre, duracion, genero, precio, ruta_bd)
        return redirect("/inicio")
        
    return render_template("editar.html", pelicula=pelicula)

# Eliminar Película
@pelicula_bp.route("/eliminar/<int:id>")
def eliminar(id):
    if "username" not in session:
        return redirect("/")
        
    PeliculaModel.eliminar(id)
    return redirect("/inicio")