from flask import Blueprint, render_template, request, redirect, session
from models.usuario_model import UsuarioModel

usuario_bp = Blueprint("usuario_bp", __name__)

# Login
@usuario_bp.route("/", methods=["GET", "POST"])
def login():
    mensaje = ""
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        
        resultado = UsuarioModel.login(username, password)
        if resultado:
            session["username"] = username
            return redirect("/inicio")
        else:
            mensaje = "Datos incorrectos"
            
    return render_template("login.html", mensaje=mensaje)

# Registro
@usuario_bp.route("/registro", methods=["GET", "POST"])
def registro():
    mensaje = ""
    if request.method == "POST":
        nombre = request.form["nombre"]
        dni = request.form["dni"]
        telefono = request.form["telefono"]
        correo = request.form["correo"]
        username = request.form["username"]
        password = request.form["password"]
        
        try:
            UsuarioModel.registrar(nombre, dni, telefono, correo, username, password)
            mensaje = "Usuario registrado con éxito"
        except Exception as e:
            mensaje = f"Error al registrar: El usuario, DNI o correo ya está en uso."
        
    return render_template("registro.html", mensaje=mensaje)

# Logout
@usuario_bp.route("/logout")
def logout():
    session.clear()
    return redirect("/")