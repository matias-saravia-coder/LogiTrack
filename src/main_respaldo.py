
from pathlib import Path

from paquete import Paquete
from gestor_paquetes import GestorPaquetes
from repositorio_json import RepositorioJSON
import logging
from configuracion_logs import configurar_logs


configurar_logs()

logger = logging.getLogger(__name__)

logger.info("Sistema LogiTrack iniciado.")

# Ruta del archivo de almacenamiento
ARCHIVO_DATOS = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "paquetes.json"
)


# Inicialización de los componentes
repositorio = RepositorioJSON(ARCHIVO_DATOS)
gestor = GestorPaquetes()


def cargar_datos():
    global gestor

    try:
        paquetes = repositorio.cargar()

        for paquete in paquetes:
            gestor.agregar_paquete(paquete)

        print(f"Se cargaron {gestor.contar_paquetes()} paquetes.")

    except (ValueError, OSError, TypeError) as error:
        print(f"Error al cargar los datos: {error}")
        print("No se iniciará el programa para proteger los datos.")
        return False

    return True


def guardar_datos():
    try:
        repositorio.guardar(gestor.paquetes)
        return True

    except OSError as error:
        print(f"Error al guardar los datos: {error}")
        return False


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

        gestor.agregar_paquete(paquete)

        if guardar_datos():
            print("Paquete registrado correctamente.")
        else:
            gestor.paquetes.remove(paquete)
            print("No se pudo guardar el paquete.")

    except ValueError as error:
        print(f"Error: {error}")


def consultar_paquetes():
    print("\n--- LISTA DE PAQUETES ---")

    paquetes = gestor.paquetes

    if not paquetes:
        print("No hay paquetes registrados.")
        return

    for paquete in paquetes:
        print("\n--------------------")
        paquete.mostrar_informacion()


def actualizar_estado():
    print("\n--- ACTUALIZAR ESTADO ---")

    codigo = input("Código del paquete: ").strip()
    nuevo_estado = input("Nuevo estado: ").strip()

    paquete = gestor.buscar_por_codigo(codigo)

    if paquete is None:
        print("No se encontró el paquete.")
        return

    estado_anterior = paquete.estado

    try:
        resultado = gestor.actualizar_estado(
            codigo,
            nuevo_estado
        )

        if resultado:
            if guardar_datos():
                print("Estado actualizado correctamente.")
            else:
                paquete.estado = estado_anterior
                print("No se pudo guardar el cambio.")

    except ValueError as error:
        print(f"Error: {error}")


def buscar_paquete():
    print("\n--- BUSCAR PAQUETE ---")

    codigo = input("Código del paquete: ").strip()

    paquete = gestor.buscar_por_codigo(codigo)

    if paquete is None:
        print("No se encontró el paquete.")
    else:
        paquete.mostrar_informacion()


def filtrar_por_estado():
    print("\n--- FILTRAR POR ESTADO ---")

    estado = input("Estado que desea buscar: ").strip()

    resultados = gestor.filtrar_por_estado(estado)

    if not resultados:
        print("No se encontraron paquetes con ese estado.")
        return

    for paquete in resultados:
        print("\n--------------------")
        paquete.mostrar_informacion()


def mostrar_estadisticas():
    print("\n--- ESTADÍSTICAS ---")

    paquetes = gestor.paquetes
    total = gestor.contar_paquetes()

    if total == 0:
        print("No hay datos para mostrar.")
        return

    estados = {}

    for paquete in paquetes:
        estado = paquete.estado

        estados[estado] = estados.get(estado, 0) + 1

    volumen_total = sum(
        paquete.calcular_volumen()
        for paquete in paquetes
    )

    entregados = sum(
        1 for paquete in paquetes
        if paquete.estado.lower() == "entregado"
    )

    porcentaje_entregados = (entregados / total) * 100

    print(f"Total de paquetes: {total}")

    print("\nPaquetes por estado:")

    for estado, cantidad in estados.items():
        print(f"{estado}: {cantidad}")

    print(f"\nVolumen total: {volumen_total:.2f} cm3")
    print(f"Paquetes entregados: {entregados}")
    print(f"Porcentaje entregado: {porcentaje_entregados:.2f}%")


def mostrar_menu():
    while True:
        print("\n========== LOGITRACK ==========")
        print("1. Registrar paquete")
        print("2. Consultar paquetes")
        print("3. Actualizar estado")
        print("4. Buscar paquete")
        print("5. Filtrar por estado")
        print("6. Mostrar estadísticas")
        print("7. Salir")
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
            print("Cerrando LogiTrack...")
            break

        else:
            print("Opción inválida. Intentá nuevamente.")


if __name__ == "__main__":
    if cargar_datos():
        mostrar_menu()


