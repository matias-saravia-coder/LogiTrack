# LogiTrack 1.0
### Sistema de gestión y seguimiento logístico

LogiTrack es una aplicación desarrollada en Python para gestionar paquetes, controlar sus estados y almacenar información logística mediante una base de datos PostgreSQL.

El proyecto busca organizar la información de los envíos, facilitar su seguimiento y generar indicadores que permitan analizar la actividad logística.

## Tecnologías utilizadas

- **Python:** lógica de negocio y desarrollo de la aplicación.
- **PostgreSQL:** almacenamiento y gestión de datos.
- **SQL:** consultas y administración de la base de datos.
- **Excel:** generación de reportes.
- **Power BI:** visualización y análisis de indicadores.
- **Pytest:** pruebas automatizadas.

## Funcionalidades principales

- Registro de paquetes.
- Consulta y búsqueda de paquetes.
- Actualización de estados.
- Validación de datos.
- Cálculo de volumen y peso facturable.
- Historial de cambios de estado.
- Persistencia de información en PostgreSQL.
- Exportación de reportes a Excel.
- Dashboard interactivo en Power BI.

## Análisis y reportes

El proyecto incorpora herramientas de análisis para visualizar información sobre:

- Cantidad total de paquetes.
- Paquetes pendientes.
- Paquetes en tránsito.
- Paquetes entregados.
- Paquetes cancelados.
- Porcentaje de entregas.
- Distribución de paquetes por destino.


## Estructura del proyecto
Aqui  presento la estructura con los archivos mas relevantes para que el proyecto pueda funcionar de forma eficiente.

LogiTrack/
│
├── data/
│   └── paquetes.json
│
├── database/
│   └── schema.sql
│
├── logs/
│   └── logitrack.log
│
├── reports/
│   ├── reporte_paquetes.xlsx
│   ├── reporte_paquetes_demo.xlsx
│   
│
├── src/
│   ├── main.py
│   ├── paquete.py
│   ├── gestor_paquetes.py
│   ├── conexion_db.py
│   ├── repositorio_postgres.py
│   ├── repositorio_json.py
│   ├── configuracion_logs.py
│   └── exportar_excel.py
│
└── tests/



## Estado del proyecto

**Versión:** 1.0

**Estado:** Desarrollo funcional y etapa de documentación.

El conjunto de datos de demostración utilizado en el dashboard contiene 100 registros, incluyendo datos ficticios para pruebas y visualización.
