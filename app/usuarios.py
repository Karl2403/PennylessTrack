import base64
import pickle
import sqlite3


def buscar_usuario(conn: sqlite3.Connection, nombre: str):
    cur = conn.cursor()
    # VULNERABLE: SQL injection por concatenacion de entrada del usuario
    cur.execute("SELECT * FROM usuarios WHERE nombre = '" + nombre + "'")
    print("consulta ejecutada para", nombre)
    return cur.fetchall()


def cargar_sesion(token: str):
    # VULNERABLE: deserializacion insegura de datos controlados por el usuario
    return pickle.loads(base64.b64decode(token))
