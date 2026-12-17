

import math


class Paquete:

    ESTADOS_VALIDOS = {
        "Pendiente",
        "En tránsito",
        "Entregado",
        "Cancelado"
    }

    ESTADOS_EQUIVALENTES = {
        "pendiente": "Pendiente",
        "en transito": "En tránsito",
        "en tránsito": "En tránsito",
        "entregado": "Entregado",
        "cancelado": "Cancelado"
    }

    def __init__(
        self,
        codigo,
        destino,
        peso,
        largo,
        ancho,
        alto,
        estado="Pendiente"
    ):

        if not isinstance(codigo, str) or not codigo.strip():
            raise ValueError("El codigo no puede estar vacio.")

        if not isinstance(destino, str) or not destino.strip():
            raise ValueError("El destino no puede estar vacio.")

        if not isinstance(estado, str) or not estado.strip():
            raise ValueError("El estado no puede estar vacio.")

        estado_normalizado = self.ESTADOS_EQUIVALENTES.get(
            estado.strip().lower()
        )

        if estado_normalizado is None:
            raise ValueError("El estado ingresado no es valido.")

        medidas = {
            "peso": peso,
            "largo": largo,
            "ancho": ancho,
            "alto": alto
        }

        for nombre, valor in medidas.items():

            if isinstance(valor, bool):
                raise ValueError(f"El {nombre} debe ser numerico.")

            if not isinstance(valor, (int, float)):
                raise ValueError(f"El {nombre} debe ser numerico.")

            if not math.isfinite(valor) or valor <= 0:
                raise ValueError(
                    f"El {nombre} debe ser mayor que cero y finito."
                )

        self.codigo = codigo.strip()
        self.destino = destino.strip()
        self.peso = peso
        self.largo = largo
        self.ancho = ancho
        self.alto = alto
        self.estado = estado_normalizado

    def calcular_volumen(self):
        return self.largo * self.ancho * self.alto

    def calcular_peso_volumetrico(self):
        return self.calcular_volumen() / 5000

    def calcular_peso_facturable(self):
        return max(
            self.peso,
            self.calcular_peso_volumetrico()
        )

    def mostrar_informacion(self):
        print(f"Codigo: {self.codigo}")
        print(f"Destino: {self.destino}")
        print(f"Peso real: {self.peso} kg")
        print(f"Largo: {self.largo} cm")
        print(f"Ancho: {self.ancho} cm")
        print(f"Alto: {self.alto} cm")
        print(f"Estado: {self.estado}")
        print(f"Volumen: {self.calcular_volumen()} cm3")
        print(
            f"Peso volumetrico: "
            f"{self.calcular_peso_volumetrico():.2f} kg"
        )
        print(
            f"Peso facturable: "
            f"{self.calcular_peso_facturable():.2f} kg"
        )

    def to_dict(self):
        return {
            "codigo": self.codigo,
            "destino": self.destino,
            "peso": self.peso,
            "largo": self.largo,
            "ancho": self.ancho,
            "alto": self.alto,
            "estado": self.estado
        }

