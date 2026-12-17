import os
import sys
from pathlib import Path

import pytest

RUTA_PROYECTO = Path(__file__).resolve().parent.parent
RUTA_SRC = RUTA_PROYECTO / "src"

sys.path.insert(0, str(RUTA_SRC))

from paquete import Paquete
from repositorio_postgres import RepositorioPostgres
from conexion_db import obtener_conexion


@pytest.fixture(autouse=True)
def limpiar_datos_prueba():
    if os.getenv("DB_NAME") != "logitrack_test":
        pytest.fail(
            "Las pruebas solo pueden ejecutarse en logitrack_test."
        )

    codigos = [
        "TEST-DB-001",
        "TEST-DB-002",
        "TEST-DB-003"
    ]

    def limpiar():
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(
                    """
                    DELETE FROM historial_estados
                    WHERE codigo_paquete = ANY(%s)
                    """,
                    (codigos,)
                )

                cursor.execute(
                    """
                    DELETE FROM paquetes
                    WHERE codigo = ANY(%s)
                    """,
                    (codigos,)
                )

    limpiar()
    yield
    limpiar()


@pytest.fixture
def repositorio():
    return RepositorioPostgres()


@pytest.fixture
def paquete_prueba():
    return Paquete(
        codigo="TEST-DB-001",
        destino="Córdoba",
        peso=3,
        largo=20,
        ancho=15,
        alto=10
    )


def test_agregar_y_buscar_paquete(repositorio, paquete_prueba):
    repositorio.agregar_paquete(paquete_prueba)

    resultado = repositorio.buscar_por_codigo("TEST-DB-001")

    assert resultado is not None
    assert resultado.codigo == "TEST-DB-001"
    assert resultado.destino == "Córdoba"
    assert resultado.estado == "Pendiente"


def test_actualizar_estado_y_consultar_historial(repositorio):
    paquete = Paquete(
        codigo="TEST-DB-002",
        destino="Rosario",
        peso=2,
        largo=10,
        ancho=10,
        alto=10
    )

    repositorio.agregar_paquete(paquete)

    actualizado = repositorio.actualizar_estado(
        "TEST-DB-002",
        "En tránsito"
    )

    historial = repositorio.listar_historial("TEST-DB-002")

    assert actualizado is True
    assert len(historial) == 2
    assert historial[0][0] is None
    assert historial[0][1] == "Pendiente"
    assert historial[1][0] == "Pendiente"
    assert historial[1][1] == "En tránsito"


def test_buscar_paquete_inexistente(repositorio):
    resultado = repositorio.buscar_por_codigo("NO-EXISTE-999")

    assert resultado is None


def test_no_permitir_transicion_invalida(repositorio):
    paquete = Paquete(
        codigo="TEST-DB-003",
        destino="Mendoza",
        peso=4,
        largo=10,
        ancho=10,
        alto=10,
        estado="Entregado"
    )

    repositorio.agregar_paquete(paquete)

    with pytest.raises(ValueError):
        repositorio.actualizar_estado(
            "TEST-DB-003",
            "En tránsito"
        )
