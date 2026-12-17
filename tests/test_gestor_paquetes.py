
import sys
from pathlib import Path

import pytest

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from paquete import Paquete
from gestor_paquetes import GestorPaquetes


def crear_paquete(codigo="PKG001", estado="Pendiente"):
    return Paquete(
        codigo,
        "Buenos Aires",
        8,
        50,
        40,
        30,
        estado
    )


def test_agregar_paquete():
    gestor = GestorPaquetes()
    paquete = crear_paquete()

    gestor.agregar_paquete(paquete)

    assert gestor.contar_paquetes() == 1


def test_rechazar_codigo_duplicado():
    gestor = GestorPaquetes()

    gestor.agregar_paquete(crear_paquete())

    with pytest.raises(ValueError):
        gestor.agregar_paquete(crear_paquete("PKG001"))


def test_buscar_paquete():
    gestor = GestorPaquetes()
    gestor.agregar_paquete(crear_paquete())

    resultado = gestor.buscar_por_codigo("PKG001")

    assert resultado is not None
    assert resultado.codigo == "PKG001"


def test_buscar_paquete_inexistente():
    gestor = GestorPaquetes()

    assert gestor.buscar_por_codigo("PKG999") is None



    def actualizar_estado(self, codigo, nuevo_estado):
        paquete = self.buscar_por_codigo(codigo)

        if paquete is None:
            return False

        if not isinstance(nuevo_estado, str) or not nuevo_estado.strip():
            raise ValueError("El estado no puede estar vacio.")

        estado_destino = Paquete.ESTADOS_EQUIVALENTES.get(
            nuevo_estado.strip().lower()
        )

        if estado_destino is None:
            raise ValueError("El estado ingresado no es valido.")

        transiciones = {
            "Pendiente": ["En tránsito", "Cancelado"],
            "En tránsito": ["Entregado", "Cancelado"],
            "Entregado": [],
            "Cancelado": []
        }

        if estado_destino not in transiciones[paquete.estado]:
            raise ValueError(
                f"No se puede cambiar de {paquete.estado} "
                f"a {estado_destino}."
            )

        paquete.estado = estado_destino
        return True



def test_filtrar_por_estado():
    gestor = GestorPaquetes()

    gestor.agregar_paquete(crear_paquete("PKG001", "Pendiente"))
    gestor.agregar_paquete(crear_paquete("PKG002", "Entregado"))

    resultado = gestor.filtrar_por_estado("Pendiente")

    assert len(resultado) == 1
    assert resultado[0].codigo == "PKG001"


def test_transicion_pendiente_a_en_transito():
    gestor = GestorPaquetes()
    gestor.agregar_paquete(crear_paquete())

    resultado = gestor.actualizar_estado(
        "PKG001",
        "En tránsito"
    )

    assert resultado is True
    assert gestor.buscar_por_codigo("PKG001").estado == "En tránsito"


def test_transicion_en_transito_a_entregado():
    gestor = GestorPaquetes()
    gestor.agregar_paquete(
        crear_paquete(estado="En tránsito")
    )

    resultado = gestor.actualizar_estado(
        "PKG001",
        "Entregado"
    )

    assert resultado is True


def test_rechazar_transicion_invalida():
    gestor = GestorPaquetes()
    gestor.agregar_paquete(
        crear_paquete(estado="Pendiente")
    )

    with pytest.raises(ValueError):
        gestor.actualizar_estado(
            "PKG001",
            "Entregado"
        )


def test_rechazar_estado_desconocido():
    gestor = GestorPaquetes()
    gestor.agregar_paquete(crear_paquete())

    with pytest.raises(ValueError):
        gestor.actualizar_estado(
            "PKG001",
            "En depósito"
        )
