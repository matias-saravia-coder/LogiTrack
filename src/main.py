
import logging

import psycopg

from paquete import Paquete
from repositorio_postgres import RepositorioPostgres
from configuracion_logs import configurar_logs


# Configuración
configurar_logs()
logger = logging.getLogger(__name__)

repositorio = RepositorioPostgres()

ESTADOS = {
    "1": "Pendiente",
    "2": "En tránsito",
    "3": "Entregado",
    "4": "Cancelado"
}


def solicitar_numero(mensaje):
    while True:
        try:
            numero = float(input(mensaje))

            if numero <= 0:
                print("El valor debe ser mayor que cero.")
                continue

            return numero

        except ValueError:
            print("Ingresá un número válido.")


def seleccionar_estado():
    print("\nEstados disponibles:")

    for numero, estado in ESTADOS.items():
        print(f"{numero}. {estado}")

    return ESTADOS.get(input("Seleccioná un estado: ").strip())


def registrar_paquete():
    print("\n--- REGISTRAR PAQUETE ---")

    codigo = input("Código: ").strip()
    destino = input("Destino: ").strip()

    peso = solicitar_numero("Peso en kg: ")
    largo = solicitar_numero("Largo en cm: ")
    ancho = solicitar_numero("Ancho en cm: ")
    alto = solicitar_numero("Alto en cm: ")

    try:
        paquete = Paquete(
            codigo,
            destino,
            peso,
            largo,
            ancho,
            alto
        )

        repositorio.agregar_paquete(paquete)

        logger.info("Paquete registrado: %s", codigo)
        print("Paquete registrado correctamente.")

    except ValueError as error:
        print(f"Error de validación: {error}")

    except psycopg.IntegrityError:
        print("Error: ya existe un paquete con ese código.")

    except psycopg.Error as error:
        logger.exception("Error al registrar el paquete.")
        print(f"Error de base de datos: {error}")


def consultar_paquetes():
    print("\n--- LISTA DE PAQUETES ---")

    try:
        paquetes = repositorio.listar_paquetes()

        if not paquetes:
            print("No hay paquetes registrados.")
            return

        for paquete in paquetes:
            print("\n--------------------")
            paquete.mostrar_informacion()

    except psycopg.Error as error:
        logger.exception("Error al consultar paquetes.")
        print(f"Error de base de datos: {error}")


def buscar_paquete():
    print("\n--- BUSCAR PAQUETE ---")

    codigo = input("Código del paquete: ").strip()

    try:
        paquete = repositorio.buscar_por_codigo(codigo)

        if paquete is None:
            print("No se encontró el paquete.")
        else:
            paquete.mostrar_informacion()

    except psycopg.Error as error:
        logger.exception("Error al buscar paquete.")
        print(f"Error de base de datos: {error}")


def actualizar_estado():
    print("\n--- ACTUALIZAR ESTADO ---")

    codigo = input("Código del paquete: ").strip()

    try:
        paquete = repositorio.buscar_por_codigo(codigo)

        if paquete is None:
            print("No se encontró el paquete.")
            return

        print(f"Estado actual: {paquete.estado}")

        nuevo_estado = seleccionar_estado()

        if nuevo_estado is None:
            print("Opción de estado inválida.")
            return

        actualizado = repositorio.actualizar_estado(
            codigo,
            nuevo_estado
        )

        if actualizado:
            logger.info(
                "Estado actualizado: %s | %s",
                codigo,
                nuevo_estado
            )
            print("Estado actualizado correctamente.")

    except ValueError as error:
        print(f"Error: {error}")

    except psycopg.Error as error:
        logger.exception("Error al actualizar estado.")
        print(f"Error de base de datos: {error}")



def filtrar_por_estado():
    print("\n--- FILTRAR POR ESTADO ---")

    estado = seleccionar_estado()

    if estado is None:
        print("Opción de estado inválida.")
        return

    try:
        resultados = repositorio.listar_por_estado(estado)

        if not resultados:
            print("No se encontraron paquetes con ese estado.")
            return

        for paquete in resultados:
            print("\n--------------------")
            paquete.mostrar_informacion()

    except psycopg.Error as error:
        logger.exception("Error al filtrar paquetes.")
        print(f"Error de base de datos: {error}")



def mostrar_estadisticas():
    print("\n--- ESTADÍSTICAS ---")

    try:
        estadisticas = repositorio.obtener_estadisticas()

        total = estadisticas[0]
        pendientes = estadisticas[1]
        en_transito = estadisticas[2]
        entregados = estadisticas[3]
        cancelados = estadisticas[4]
        volumen_total = estadisticas[5]

        if total == 0:
            print("No hay datos para mostrar.")
            return

        porcentaje_entregados = (entregados / total) * 100

        print(f"Total de paquetes: {total}")

        print("\nPaquetes por estado:")
        print(f"Pendientes: {pendientes}")
        print(f"En tránsito: {en_transito}")
        print(f"Entregados: {entregados}")
        print(f"Cancelados: {cancelados}")

        print(f"\nVolumen total: {volumen_total:.2f} cm3")
        print(f"Paquetes entregados: {entregados}")
        print(f"Porcentaje entregado: {porcentaje_entregados:.2f}%")

    except psycopg.Error as error:
        logger.exception("Error al mostrar estadísticas.")
        print(f"Error de base de datos: {error}")


def consultar_historial():
    print("\n--- HISTORIAL DE ESTADOS ---")

    codigo = input("Código del paquete: ").strip()

    try:
        paquete = repositorio.buscar_por_codigo(codigo)

        if paquete is None:
            print("No se encontró el paquete.")
            return

        historial = repositorio.listar_historial(codigo)

        if not historial:
            print("No hay historial disponible.")
            return

        for anterior, nuevo, fecha in historial:
            anterior = anterior if anterior else "Inicio"
            print(f"{fecha} | {anterior} -> {nuevo}")

    except psycopg.Error as error:
        logger.exception("Error al consultar historial.")
        print(f"Error de base de datos: {error}")


def mostrar_menu():
    while True:
        print("\n========== LOGITRACK ==========")
        print("1. Registrar paquete")
        print("2. Consultar paquetes")
        print("3. Actualizar estado")
        print("4. Buscar paquete")
        print("5. Filtrar por estado")
        print("6. Mostrar estadísticas")
        print("7. Consultar historial")
        print("8. Salir")
        print("===============================")

        opcion = input("Seleccioná una opción: ").strip()

        if opcion == "1":
            registrar_paquete()

        elif opcion == "2":
            consultar_paquetes()

        elif opcion == "3":
            actualizar_estado()

        elif opcion == "4":
            buscar_paquete()

        elif opcion == "5":
            filtrar_por_estado()

        elif opcion == "6":
            mostrar_estadisticas()

        elif opcion == "7":
            consultar_historial()

        elif opcion == "8":
            print("Cerrando LogiTrack...")
            logger.info("Sistema LogiTrack cerrado.")
            break

        else:
            print("Opción inválida. Intentá nuevamente.")


if __name__ == "__main__":
    print("\nLOGITRACK 1.0")
    print("Sistema de gestión logística")

    try:
        repositorio.listar_paquetes()
        logger.info("Conexión con PostgreSQL establecida.")
        print("Conexión con PostgreSQL establecida.")
        mostrar_menu()

    except psycopg.Error as error:
        logger.exception("No se pudo iniciar LogiTrack.")
        print(f"No se pudo conectar con PostgreSQL: {error}")


