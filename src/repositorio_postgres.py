
from conexion_db import obtener_conexion
from paquete import Paquete


class RepositorioPostgres:

    @staticmethod
    def convertir_registro(registro):
        return Paquete(
            codigo=registro[0],
            destino=registro[1],
            peso=float(registro[2]),
            largo=float(registro[3]),
            ancho=float(registro[4]),
            alto=float(registro[5]),
            estado=registro[6]
        )

    def agregar_paquete(self, paquete):
        consulta_paquete = """
            INSERT INTO paquetes (
                codigo, destino, peso, largo, ancho, alto, estado
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        consulta_historial = """
            INSERT INTO historial_estados (
                codigo_paquete, estado_anterior, estado_nuevo
            )
            VALUES (%s, NULL, %s)
        """

        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(
                    consulta_paquete,
                    (
                        paquete.codigo,
                        paquete.destino,
                        paquete.peso,
                        paquete.largo,
                        paquete.ancho,
                        paquete.alto,
                        paquete.estado
                    )
                )

                cursor.execute(
                    consulta_historial,
                    (paquete.codigo, paquete.estado)
                )

    def buscar_por_codigo(self, codigo):
        consulta = """
            SELECT codigo, destino, peso, largo, ancho, alto, estado
            FROM paquetes
            WHERE codigo = %s
        """

        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(consulta, (codigo,))
                registro = cursor.fetchone()

        if registro is None:
            return None

        return self.convertir_registro(registro)

    def listar_paquetes(self):
        consulta = """
            SELECT codigo, destino, peso, largo, ancho, alto, estado
            FROM paquetes
            ORDER BY fecha_creacion DESC
        """

        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(consulta)
                registros = cursor.fetchall()

        return [
            self.convertir_registro(registro)
            for registro in registros
        ]

    
    def listar_por_estado(self, estado):
        consulta = """
            SELECT codigo, destino, peso, largo, ancho, alto, estado
            FROM paquetes
            WHERE estado = %s
            ORDER BY fecha_creacion DESC
        """

        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(consulta, (estado,))
                registros = cursor.fetchall()

        return [
            self.convertir_registro(registro)
            for registro in registros
        ]

    
    def obtener_estadisticas(self):
        consulta = """
            SELECT
                COUNT(*) AS total,
                COUNT(*) FILTER (WHERE estado = 'Pendiente') AS pendientes,
                COUNT(*) FILTER (WHERE estado = 'En tránsito') AS en_transito,
                COUNT(*) FILTER (WHERE estado = 'Entregado') AS entregados,
                COUNT(*) FILTER (WHERE estado = 'Cancelado') AS cancelados,
                COALESCE(SUM(largo * ancho * alto), 0) AS volumen_total
            FROM paquetes
        """

        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(consulta)
                resultado = cursor.fetchone()

        return resultado



    def actualizar_estado(self, codigo, nuevo_estado):
        transiciones = {
            "Pendiente": ["En tránsito", "Cancelado"],
            "En tránsito": ["Entregado", "Cancelado"],
            "Entregado": [],
            "Cancelado": []
        }

        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:

                cursor.execute(
                    """
                    SELECT estado
                    FROM paquetes
                    WHERE codigo = %s
                    FOR UPDATE
                    """,
                    (codigo,)
                )

                registro = cursor.fetchone()

                if registro is None:
                    return False

                estado_anterior = registro[0]



                if nuevo_estado not in transiciones:
                    raise ValueError("Estado no válido.")

                if nuevo_estado not in transiciones[estado_anterior]:
                    raise ValueError(
                        f"No se puede cambiar de {estado_anterior} "
                        f"a {nuevo_estado}."
                    )

                cursor.execute(
                    """
                    UPDATE paquetes
                    SET estado = %s
                    WHERE codigo = %s
                    """,
                    (nuevo_estado, codigo)
                )

                cursor.execute(
                    """
                    INSERT INTO historial_estados (
                        codigo_paquete, estado_anterior, estado_nuevo
                    )
                    VALUES (%s, %s, %s)
                    """,
                    (codigo, estado_anterior, nuevo_estado)
                )

        return True

    def listar_historial(self, codigo):
        consulta = """
            SELECT estado_anterior, estado_nuevo, fecha_cambio
            FROM historial_estados
            WHERE codigo_paquete = %s
            ORDER BY fecha_cambio ASC, id ASC
        """

        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(consulta, (codigo,))
                registros = cursor.fetchall()

        return registros

