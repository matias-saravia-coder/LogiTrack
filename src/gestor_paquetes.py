from paquete import Paquete
import logging

from paquete import Paquete

logger = logging.getLogger(__name__)

class GestorPaquetes:

    def __init__(self):
        self.paquetes = []

    def agregar_paquete(self, paquete):
        for existente in self.paquetes:
            if existente.codigo.lower() == paquete.codigo.lower():
                raise ValueError("Ya existe un paquete con ese codigo.")

        self.paquetes.append(paquete)
        logger.info(
    "Paquete registrado: %s | Destino: %s",
    paquete.codigo,
    paquete.destino
)

    def buscar_por_codigo(self, codigo):
        for paquete in self.paquetes:
            if paquete.codigo.lower() == codigo.lower():
                return paquete

        return None


    def actualizar_estado(self, codigo, nuevo_estado):
        paquete = self.buscar_por_codigo(codigo)

        if paquete is None:
           logger.warning(
        "Intento de actualizar un paquete inexistente: %s",
        codigo
    )
           return False

        if not isinstance(nuevo_estado, str) or not nuevo_estado.strip():
            raise ValueError("El estado no puede estar vacio.")

        estado_destino = Paquete.ESTADOS_EQUIVALENTES.get(
            nuevo_estado.strip().lower()
        )

        if estado_destino is None:
             logger.warning(
              "Intento de asignar un estado inválido al paquete %s: %s",
              codigo,
              nuevo_estado
    )
             raise ValueError("El estado ingresado no es valido.")


        transiciones = {
            "Pendiente": ["En tránsito", "Cancelado"],
            "En tránsito": ["Entregado", "Cancelado"],
            "Entregado": [],
            "Cancelado": []
        }

        if estado_destino not in transiciones[paquete.estado]:
            logger.warning(
                "Transición no permitida para %s: %s -> %s",
                codigo,
                paquete.estado,
                estado_destino
            )

            raise ValueError(
                f"No se puede cambiar de {paquete.estado} "
                f"a {estado_destino}."
            )

        paquete.estado = estado_destino

        logger.info(
    "Estado actualizado: %s | Nuevo estado: %s",
    paquete.codigo,
    estado_destino
)

        return True


    def filtrar_por_estado(self, estado):
        return [
            paquete
            for paquete in self.paquetes
            if paquete.estado.lower() == estado.lower()
        ]

    def contar_paquetes(self):
        return len(self.paquetes)
