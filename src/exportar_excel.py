
from pathlib import Path

import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo

from conexion_db import obtener_conexion


RUTA_PROYECTO = Path(__file__).resolve().parent.parent
RUTA_REPORTES = RUTA_PROYECTO / "reports"


def obtener_datos():

    consulta_paquetes = """
        SELECT
            codigo,
            destino,
            peso,
            largo,
            ancho,
            alto,
            estado,
            fecha_creacion
        FROM paquetes
        ORDER BY fecha_creacion DESC
    """

    consulta_estadisticas = """
        SELECT
            COUNT(*) AS total_paquetes,
            COUNT(*) FILTER (WHERE estado = 'Pendiente') AS pendientes,
            COUNT(*) FILTER (WHERE estado = 'En tránsito') AS en_transito,
            COUNT(*) FILTER (WHERE estado = 'Entregado') AS entregados,
            COUNT(*) FILTER (WHERE estado = 'Cancelado') AS cancelados,
            COALESCE(SUM(largo * ancho * alto), 0) AS volumen_total
        FROM paquetes
    """

    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:

            cursor.execute(consulta_paquetes)
            registros = cursor.fetchall()
            columnas = [columna.name for columna in cursor.description]

            df_paquetes = pd.DataFrame(registros, columns=columnas)

            cursor.execute(consulta_estadisticas)
            estadisticas = cursor.fetchone()

    df_estadisticas = pd.DataFrame([
        ["Total de paquetes", estadisticas[0]],
        ["Pendientes", estadisticas[1]],
        ["En tránsito", estadisticas[2]],
        ["Entregados", estadisticas[3]],
        ["Cancelados", estadisticas[4]],
        ["Volumen total (cm³)", float(estadisticas[5])]
    ], columns=["Indicador", "Valor"])

    total = estadisticas[0]
    entregados = estadisticas[3]

    porcentaje = (entregados / total * 100) if total > 0 else 0

    df_estadisticas.loc[len(df_estadisticas)] = [
        "Porcentaje de entregas",
        round(porcentaje, 2)
    ]

    return df_paquetes, df_estadisticas


def aplicar_formato_paquetes(hoja, cantidad_registros):

    for celda in hoja[1]:
        celda.font = Font(bold=True, color="FFFFFF")
        celda.fill = PatternFill(
            fill_type="solid",
            fgColor="1F4E78"
        )
        celda.alignment = Alignment(horizontal="center")

    if cantidad_registros > 0:
        tabla = Table(
            displayName="TablaPaquetes",
            ref=hoja.dimensions
        )

        tabla.tableStyleInfo = TableStyleInfo(
            name="TableStyleMedium2",
            showFirstColumn=False,
            showLastColumn=False,
            showRowStripes=True,
            showColumnStripes=False
        )

        hoja.add_table(tabla)

    for columna in hoja.columns:
        letra = columna[0].column_letter
        ancho = max(len(str(c.value or "")) for c in columna)
        hoja.column_dimensions[letra].width = min(ancho + 4, 25)

    for fila in hoja.iter_rows(min_row=2):
        for celda in fila:
            if celda.column in (3, 4, 5, 6):
                celda.number_format = "0.00"

            if celda.column == 8:
                celda.number_format = "dd/mm/yyyy hh:mm"

    hoja.freeze_panes = "A2"


def aplicar_formato_estadisticas(hoja):

    for celda in hoja[1]:
        celda.font = Font(bold=True, color="FFFFFF")
        celda.fill = PatternFill(
            fill_type="solid",
            fgColor="1F4E78"
        )
        celda.alignment = Alignment(horizontal="center")

    hoja.column_dimensions["A"].width = 30
    hoja.column_dimensions["B"].width = 22

    for fila in range(2, hoja.max_row + 1):
        hoja.cell(row=fila, column=2).alignment = Alignment(
            horizontal="center"
        )

        if hoja.cell(row=fila, column=1).value == "Porcentaje de entregas":
            hoja.cell(row=fila, column=2).number_format = '0.00"%"'


def exportar_paquetes_excel():

    RUTA_REPORTES.mkdir(exist_ok=True)

    df_paquetes, df_estadisticas = obtener_datos()

    ruta_archivo = RUTA_REPORTES / "reporte_paquetes.xlsx"

    with pd.ExcelWriter(ruta_archivo, engine="openpyxl") as writer:

        df_paquetes.to_excel(
            writer,
            sheet_name="Paquetes",
            index=False
        )

        df_estadisticas.to_excel(
            writer,
            sheet_name="Estadísticas",
            index=False
        )

        aplicar_formato_paquetes(
            writer.sheets["Paquetes"],
            len(df_paquetes)
        )

        aplicar_formato_estadisticas(
            writer.sheets["Estadísticas"]
        )

    print("Reporte Excel generado correctamente.")
    print(f"Paquetes exportados: {len(df_paquetes)}")
    print(f"Hojas creadas: Paquetes y Estadísticas")
    print(f"Archivo: {ruta_archivo}")


if __name__ == "__main__":
    exportar_paquetes_excel()


