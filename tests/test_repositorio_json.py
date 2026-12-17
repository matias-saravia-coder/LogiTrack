
import sys
from pathlib import Path

import pytest

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from paquete import Paquete
from repositorio_json import RepositorioJSON


def crear_paquete():
    return Paquete(
        "PKG001",
        "Buenos Aires",
        8,
        50,
        40,
        30
    )


def test_guardar_y_cargar_paquetes(tmp_path):
    ruta = tmp_path / "paquetes.json"
    repositorio = RepositorioJSON(ruta)

    paquete = crear_paquete()

    repositorio.guardar([paquete])
    paquetes = repositorio.cargar()

    assert len(paquetes) == 1
    assert paquetes[0].codigo == "PKG001"
    assert paquetes[0].destino == "Buenos Aires"


def test_crear_archivo_si_no_existe(tmp_path):
    ruta = tmp_path / "nuevo.json"
    repositorio = RepositorioJSON(ruta)

    paquetes = repositorio.cargar()

    assert paquetes == []
    assert ruta.exists()


def test_rechazar_json_invalido(tmp_path):
    ruta = tmp_path / "paquetes.json"
    ruta.write_text("{datos incorrectos", encoding="utf-8")

    repositorio = RepositorioJSON(ruta)

    with pytest.raises(ValueError):
        repositorio.cargar()
