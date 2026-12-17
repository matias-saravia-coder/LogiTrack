
import sys
from pathlib import Path

import pytest

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from paquete import Paquete
from gestor_paquetes import GestorPaquetes
from repositorio_json import RepositorioJSON


def crear_paquete(codigo, destino="Buenos Aires"):
    return Paquete(
        codigo,
        destino,
        8,
        50,
        40,
        30
    )


def test_guardar_y_recuperar_varios_paquetes(tmp_path):
    ruta = tmp_path / "paquetes.json"

    repositorio = RepositorioJSON(ruta)
    gestor = GestorPaquetes()

    gestor.agregar_paquete(crear_paquete("PKG001"))
    gestor.agregar_paquete(crear_paquete("PKG002", "Córdoba"))
    gestor.agregar_paquete(crear_paquete("PKG003", "Rosario"))

    repositorio.guardar(gestor.paquetes)

    gestor_recuperado = GestorPaquetes()

    paquetes_cargados = repositorio.cargar()

    for paquete in paquetes_cargados:
        gestor_recuperado.agregar_paquete(paquete)

    assert gestor_recuperado.contar_paquetes() == 3
    assert gestor_recuperado.buscar_por_codigo("PKG001") is not None
    assert gestor_recuperado.buscar_por_codigo("PKG002") is not None
    assert gestor_recuperado.buscar_por_codigo("PKG003") is not None


def test_actualizar_estado_y_persistir(tmp_path):
    ruta = tmp_path / "paquetes.json"

    repositorio = RepositorioJSON(ruta)
    gestor = GestorPaquetes()

    gestor.agregar_paquete(crear_paquete("PKG004"))

    gestor.actualizar_estado("PKG004", "En tránsito")
    gestor.actualizar_estado("PKG004", "Entregado")

    repositorio.guardar(gestor.paquetes)

    paquetes_recuperados = repositorio.cargar()

    assert len(paquetes_recuperados) == 1
    assert paquetes_recuperados[0].codigo == "PKG004"
    assert paquetes_recuperados[0].estado == "Entregado"

    
def test_no_perder_datos_al_recargar(tmp_path):
    ruta = tmp_path / "paquetes.json"

    repositorio = RepositorioJSON(ruta)
    gestor = GestorPaquetes()

    gestor.agregar_paquete(crear_paquete("PKG005"))
    repositorio.guardar(gestor.paquetes)

    gestor_nuevo = GestorPaquetes()

    for paquete in repositorio.cargar():
        gestor_nuevo.agregar_paquete(paquete)

    assert gestor_nuevo.contar_paquetes() == 1
    assert gestor_nuevo.buscar_por_codigo("PKG005").destino == "Buenos Aires"
