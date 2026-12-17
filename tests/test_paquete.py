
import sys
from pathlib import Path

import pytest

# Permite importar el módulo paquete.py desde src
sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from paquete import Paquete


def crear_paquete():
    return Paquete(
        "PKG001",
        "Buenos Aires",
        8,
        50,
        40,
        30
    )


def test_crear_paquete():
    paquete = crear_paquete()

    assert paquete.codigo == "PKG001"
    assert paquete.destino == "Buenos Aires"
    assert paquete.peso == 8


def test_calcular_volumen():
    paquete = crear_paquete()

    assert paquete.calcular_volumen() == 60000


def test_calcular_peso_volumetrico():
    paquete = crear_paquete()

    assert paquete.calcular_peso_volumetrico() == 12


def test_calcular_peso_facturable():
    paquete = crear_paquete()

    assert paquete.calcular_peso_facturable() == 12


def test_rechazar_codigo_vacio():
    with pytest.raises(ValueError):
        Paquete("", "Buenos Aires", 8, 50, 40, 30)


def test_rechazar_peso_cero():
    with pytest.raises(ValueError):
        Paquete("PKG002", "Buenos Aires", 0, 50, 40, 30)


def test_rechazar_dimensiones_cero():
    with pytest.raises(ValueError):
        Paquete("PKG003", "Buenos Aires", 8, 0, 40, 30)


def test_convertir_paquete_a_diccionario():
    paquete = crear_paquete()

    datos = paquete.to_dict()

    assert datos["codigo"] == "PKG001"
    assert datos["destino"] == "Buenos Aires"
    assert datos["peso"] == 8
    assert datos["largo"] == 50
    assert datos["ancho"] == 40
    assert datos["alto"] == 30
    assert datos["estado"] == "Pendiente"


def test_rechazar_destino_vacio():
    with pytest.raises(ValueError):
        Paquete("PKG004", "", 8, 50, 40, 30)


def test_rechazar_peso_infinito():
    with pytest.raises(ValueError):
        Paquete("PKG010", "Buenos Aires", float("inf"), 50, 40, 30)


def test_rechazar_peso_nan():
    with pytest.raises(ValueError):
        Paquete("PKG011", "Buenos Aires", float("nan"), 50, 40, 30)


def test_eliminar_espacios_del_codigo_y_destino():
    paquete = Paquete(
        " PKG012 ",
        " Buenos Aires ",
        8,
        50,
        40,
        30
    )

    assert paquete.codigo == "PKG012"
    assert paquete.destino == "Buenos Aires"


def test_rechazar_estado_vacio():
    with pytest.raises(ValueError):
        Paquete("PKG013", "Buenos Aires", 8, 50, 40, 30, "")
