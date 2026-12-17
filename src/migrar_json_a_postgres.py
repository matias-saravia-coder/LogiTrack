
from repositorio_json import RepositorioJSON
from repositorio_postgres import RepositorioPostgres
from pathlib import Path

RUTA_PROYECTO = Path(__file__).resolve().parent.parent
ARCHIVO_JSON = RUTA_PROYECTO / "data" / "paquetes.json"

json = RepositorioJSON(ARCHIVO_JSON)
postgres = RepositorioPostgres()


def migrar():
    paquetes = json.cargar()

    if not paquetes:
        print("No hay paquetes para migrar.")
        return

    if postgres.listar_paquetes():
        print("La base de datos PostgreSQL no está vacía.")
        print("Se cancela la migración para evitar duplicados.")
        return

    migrados = 0

    try:
        for paquete in paquetes:
            postgres.agregar_paquete(paquete)
            migrados += 1

        print(f"Migración completada: {migrados} paquetes.")

    except Exception as error:
        print(f"Error durante la migración: {error}")
        print("La migración no se completó correctamente.")


if __name__ == "__main__":
    migrar()
