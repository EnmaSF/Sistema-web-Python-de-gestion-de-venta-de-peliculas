import mysql.connector

def conectar():
    
    conexion = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="tarea2_python"
    )
    
    return conexion