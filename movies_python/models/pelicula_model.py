from config.db import conectar

class PeliculaModel:

    @classmethod
    def mostrar(cls):
        conexion = conectar()
        cursor = conexion.cursor()
        sql = "SELECT id, nombre, duracion, genero, precio, imagen FROM peliculas"
        cursor.execute(sql)
        peliculas = cursor.fetchall()
        cursor.close()
        conexion.close()
        return peliculas

    @classmethod
    def insertar(cls, nombre, duracion, genero, precio, imagen):
        conexion = conectar()
        cursor = conexion.cursor()
        sql = "INSERT INTO peliculas (nombre, duracion, genero, precio, imagen) VALUES (%s, %s, %s, %s, %s)"
        valores = (nombre, duracion, genero, precio, imagen)
        cursor.execute(sql, valores)
        conexion.commit()  
        cursor.close()
        conexion.close()

    @classmethod
    def obtener(cls, id_pelicula):
        conexion = conectar()
        cursor = conexion.cursor()
        sql = "SELECT id, nombre, duracion, genero, precio, imagen FROM peliculas WHERE id = %s"
        cursor.execute(sql, (id_pelicula,))
        pelicula = cursor.fetchone()
        cursor.close()
        conexion.close()
        return pelicula

    @classmethod
    def actualizar(cls, id_pelicula, nombre, duracion, genero, precio, imagen):
        conexion = conectar()
        cursor = conexion.cursor()
        sql = """
            UPDATE peliculas 
            SET nombre = %s, duracion = %s, genero = %s, precio = %s, imagen = %s 
            WHERE id = %s
        """
        valores = (nombre, duracion, genero, precio, imagen, id_pelicula)
        cursor.execute(sql, valores)
        conexion.commit()
        cursor.close()
        conexion.close()

    @classmethod
    def eliminar(cls, id_pelicula):
        conexion = conectar()
        cursor = conexion.cursor()
        sql = "DELETE FROM peliculas WHERE id = %s"
        cursor.execute(sql, (id_pelicula,))
        conexion.commit()
        cursor.close()
        conexion.close()