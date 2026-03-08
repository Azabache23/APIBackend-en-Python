import psycopg2
from psycopg2.extras import RealDictCursor
import os

DB_CONFIG = {
    "host": "localhost",
    "database": "clientes_app",
    "user": "admin",
    "password": "admin123",
    "port": 5432
}

def getConexion():
    conexion = psycopg2.connect(**DB_CONFIG)
    return conexion

def getClientes():
    with getConexion() as conexion:
        with conexion.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT * FROM clientes")
            return cur.fetchall()

def autenticarUsuario(username):
    with psycopg2.connect(dbname="usuarios_API", user="admin", password="postgres") as conexion:
        with conexion.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT * FROM usuarios WHERE username = %s", (username,))
            return cur.fetchone()