
import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv


RUTA_PROYECTO = Path(__file__).resolve().parent.parent

load_dotenv(RUTA_PROYECTO / ".env")



def obtener_conexion():

    password = os.getenv("DB_PASSWORD")

    if not password:
        raise RuntimeError(
            "No se encontro la contraseña DB_PASSWORD."
        )

    nombre_db = os.getenv("DB_NAME", "logitrack")

    return psycopg.connect(
        host="127.0.0.1",
        port=5432,
        dbname=nombre_db,
        user="postgres",
        password=password
    )

