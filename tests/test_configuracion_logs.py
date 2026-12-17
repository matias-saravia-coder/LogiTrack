import sys
from pathlib import Path
import logging

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from configuracion_logs import configurar_logs

def test_configurar_logs_crea_archivo_log(tmp_path, monkeypatch):

    ruta_log = tmp_path / "logitrack.log"

    monkeypatch.setattr(
        "configuracion_logs.RUTA_ARCHIVO_LOG",
        ruta_log
    )

    configurar_logs()

    logger = logging.getLogger("test_logitrack")

    logger.info("Prueba de registro de actividad")

    for handler in logging.getLogger().handlers:
        handler.flush()

    assert ruta_log.exists()

    contenido = ruta_log.read_text(encoding="utf-8")

    assert "Prueba de registro de actividad" in contenido
