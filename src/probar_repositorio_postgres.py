
from paquete import Paquete
from repositorio_postgres import RepositorioPostgres
from conexion_db import obtener_conexion


repositorio = RepositorioPostgres()

paquete = Paquete(
    codigo="TEST-HISTORIAL",
    destino="Buenos Aires",
    peso=5,
    largo=30,
    ancho=20,
    alto=15
)

try:
    # 1. Registrar paquete
    repositorio.agregar_paquete(paquete)
    print("1. Paquete registrado correctamente.")

    # 2. Consultar estado inicial
    encontrado = repositorio.buscar_por_codigo("TEST-HISTORIAL")
    print("2. Estado inicial:", encontrado.estado)

    # 3. Actualizar estado
    actualizado = repositorio.actualizar_estado(
        "TEST-HISTORIAL",
        "En tránsito"
    )

    print("3. Estado actualizado:", actualizado)

    # 4. Consultar historial
    historial = repositorio.listar_historial("TEST-HISTORIAL")

    print("4. Historial de estados:")

    for anterior, nuevo, fecha in historial:
        print(anterior, "->", nuevo, "|", fecha)

finally:
    # Eliminar el registro de prueba y su historial
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(
                "DELETE FROM historial_estados WHERE codigo_paquete = %s",
                ("TEST-HISTORIAL",)
            )
            cursor.execute(
                "DELETE FROM paquetes WHERE codigo = %s",
                ("TEST-HISTORIAL",)
            )

    print("5. Prueba finalizada. Registro temporal eliminado.")
