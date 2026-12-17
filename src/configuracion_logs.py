
import logging
from pathlib import Path


RUTA_PROYECTO = Path(__file__).resolve().parent.parent
RUTA_LOGS = RUTA_PROYECTO / "logs"
RUTA_LOGS.mkdir(exist_ok=True)

RUTA_ARCHIVO_LOG = RUTA_LOGS / "logitrack.log"


def configurar_logs():

    logging.basicConfig(
        level=logging.INFO,
        format=(
            "%(asctime)s | %(levelname)s | %(message)s"
        ),
        handlers=[
            logging.FileHandler(
                RUTA_ARCHIVO_LOG,
                encoding="utf-8"
            )
        ],
        force=True
    )
