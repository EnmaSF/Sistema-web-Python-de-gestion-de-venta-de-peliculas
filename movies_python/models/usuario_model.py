from config.db import conectar

class UsuarioModel:
    
    @staticmethod
    def login(username, password):
        conexion = conectar()
        cursor = conexion.cursor()
        sql = "SELECT * FROM usuario WHERE username=%s AND PASSWORD=%s"
        cursor.execute(sql, (username, password))
        resultado = cursor.fetchone()
        conexion.close()
        return resultado
        
    @staticmethod
    def registrar(nombre, dni, telefono, correo, username, password):
        conexion = conectar()
        cursor = conexion.cursor()
        sql = """
            INSERT INTO usuario (nombre, dni, telefono, correo, username, PASSWORD) 
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        valores = (nombre, dni, telefono, correo, username, password)
        cursor.execute(sql, valores)
        conexion.commit()
        conexion.close()