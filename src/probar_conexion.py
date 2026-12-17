
from conexion_db import obtener_conexion


try:
    conexion = obtener_conexion()
    print("Conexion con PostgreSQL exitosa.")

    conexion.close()

except Exception as error:
    print("Error de conexion:", error)
