
import json
from pathlib import Path

from paquete import Paquete


class RepositorioJSON:

    def __init__(self, ruta_archivo):
        self.ruta_archivo = Path(ruta_archivo)

    def cargar(self):
        self.ruta_archivo.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        if not self.ruta_archivo.exists():
            self.guardar([])

        try:
            with open(
                self.ruta_archivo,
                "r",
                encoding="utf-8"
            ) as archivo:
                datos = json.load(archivo)

            if not isinstance(datos, list):
                raise ValueError(
                    "El archivo debe contener una lista."
                )

            paquetes = []

            for dato in datos:
                if not isinstance(dato, dict):
                    raise ValueError(
                        "Hay un registro con formato incorrecto."
                    )

                paquetes.append(Paquete(**dato))

            return paquetes

        except json.JSONDecodeError as error:
            raise ValueError(
                "El archivo JSON contiene datos inválidos."
            ) from error

    def guardar(self, paquetes):
        self.ruta_archivo.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        datos = [
            paquete.to_dict()
            for paquete in paquetes
        ]

        ruta_temporal = self.ruta_archivo.with_suffix(
            self.ruta_archivo.suffix + ".tmp"
        )

        try:
            with open(
                ruta_temporal,
                "w",
                encoding="utf-8"
            ) as archivo:
                json.dump(
                    datos,
                    archivo,
                    indent=4,
                    ensure_ascii=False
                )

            ruta_temporal.replace(self.ruta_archivo)

        except OSError:
            if ruta_temporal.exists():
                ruta_temporal.unlink()
            raise
