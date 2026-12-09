import sqlite3


def buscar_usuario(nombre):
    with sqlite3.connect("usuarios.db") as conexion:
        cursor = conexion.cursor()
        consulta = "SELECT * FROM usuarios WHERE nombre = ?"
        cursor.execute(consulta, (nombre,))
        return cursor.fetchall()
