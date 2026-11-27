"""Mide RNF-02 y ensaya respaldo/restauración usando solo datos temporales sintéticos."""

import json
import platform
import secrets
import shutil
import sqlite3
import statistics
import sys
import tempfile
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter

ROOT = Path(__file__).resolve().parents[1]
TOTAL_TICKETS = 1000
REPETICIONES = 30
UMBRAL_SEGUNDOS = 2.0


def require(condition: bool, message: str) -> None:
    """Detiene la verificación si falla una condición, incluso con Python optimizado."""
    if not condition:
        raise RuntimeError(message)


def measure_paginated_api(app, actor_id: int) -> dict:
    """Mide 30 peticiones WSGI secuenciales, sin red y sin un calentamiento previo."""
    elapsed = []
    client = app.test_client()
    with client.session_transaction() as session:
        session["user_id"] = actor_id
    for _ in range(REPETICIONES):
        start = perf_counter()
        response = client.get("/api/tickets?page=1")
        duration = perf_counter() - start
        require(response.status_code == 200, "El listado no devolvió HTTP 200")
        require(len(response.json["items"]) == 25, "La primera página no contiene 25 tickets")
        elapsed.append(duration)
    return {
        "requisito": "RNF-02",
        "metodo": "GET /api/tickets?page=1 mediante Flask test_client WSGI local sin red",
        "tickets_cargados": TOTAL_TICKETS,
        "registros_por_respuesta": 25,
        "repeticiones_secuenciales": REPETICIONES,
        "calentamiento_previo": False,
        "umbral_estricto_segundos": UMBRAL_SEGUNDOS,
        "min_segundos": min(elapsed),
        "p50_segundos": statistics.median(elapsed),
        "max_segundos": max(elapsed),
        "muestras_segundos": elapsed,
        "cumple_todas_menores_al_umbral": max(elapsed) < UMBRAL_SEGUNDOS,
    }


def verify_operation() -> dict:
    """Crea 1000 tickets, mide listado y restaura un respaldo de SQLite en otra carpeta."""
    # Ejecución directa desde la raíz sin instalar el paquete.
    sys.path.insert(0, str(ROOT))
    from mesa_ayuda.app import create_app
    from mesa_ayuda.db import create_user, get_db
    from mesa_ayuda.service import create_ticket, history, list_tickets

    with tempfile.TemporaryDirectory(prefix="mesa-ayuda-operacion-") as temporary:
        folder = Path(temporary)
        source = folder / "origen" / "mesa.sqlite"
        backup = folder / "respaldo.sqlite"
        restored = folder / "restauracion" / "mesa.sqlite"
        secret = secrets.token_hex(32)
        app = create_app({"TESTING": True, "DATABASE": str(source), "SECRET_KEY": secret})
        with app.app_context():
            coordinator_id = create_user(
                "operacion.coordinador", secrets.token_urlsafe(24), "coordinador"
            )
            actor = {"id": coordinator_id, "role": "coordinador"}
            for number in range(1, TOTAL_TICKETS + 1):
                create_ticket(actor, {
                    "asunto": f"Incidente sintético {number:04d}",
                    "descripcion": "Equipo ficticio sin conexión en una verificación local",
                    "prioridad": "alta" if number % 2 else "media",
                })
            db = get_db()
            source_counts = {
                "tickets": db.execute("SELECT count(*) FROM tickets").fetchone()[0],
                "events": db.execute("SELECT count(*) FROM events").fetchone()[0],
            }
            require(source_counts == {"tickets": 1000, "events": 1000},
                    "La población sintética no coincide con el volumen esperado")
            expected_page = [item["id"] for item in list_tickets(actor)]
            with closing(sqlite3.connect(backup)) as destination:
                db.backup(destination)

        performance = measure_paginated_api(app, coordinator_id)
        start_restore = perf_counter()
        restored.parent.mkdir(parents=True)
        shutil.copy2(backup, restored)
        restored_app = create_app({
            "TESTING": True, "DATABASE": str(restored), "SECRET_KEY": secret
        })
        with restored_app.app_context():
            db = get_db()
            restored_counts = {
                "tickets": db.execute("SELECT count(*) FROM tickets").fetchone()[0],
                "events": db.execute("SELECT count(*) FROM events").fetchone()[0],
            }
            integrity = db.execute("PRAGMA integrity_check").fetchone()[0]
            actual_page = [item["id"] for item in list_tickets(actor)]
            restored_history = history(actor, 1)
        restore_seconds = perf_counter() - start_restore
        require(source_counts == restored_counts, "La copia restaurada perdió registros")
        require(integrity == "ok", "La base restaurada no superó integrity_check")
        require(actual_page == expected_page, "El listado restaurado cambió")
        require(len(restored_history) == 1 and restored_history[0]["accion"] == "creado",
                "El historial del ticket de muestra no se pudo recuperar")
        require(performance["cumple_todas_menores_al_umbral"],
                "No se cumple el umbral local de RNF-02")

    return {
        "ejecutado_utc": datetime.now(timezone.utc).isoformat(),
        "python": platform.python_version(),
        "sistema": platform.system(),
        "rendimiento": performance,
        "recuperacion": {
            "metodo": "sqlite3.Connection.backup y copia a archivo de restauración independiente",
            "origen": source_counts,
            "restaurado": restored_counts,
            "integrity_check": integrity,
            "primera_pagina_identica": actual_page == expected_page,
            "historial_ticket_muestra_recuperado": len(restored_history) == 1,
            "segundos_copiar_reabrir_y_verificar": restore_seconds,
            "resultado": "aprobado",
        },
        "aislamiento": {
            "base_original_del_proyecto_modificada": False,
            "directorio_temporal_eliminado_al_terminar": True,
            "contraseñas_y_clave_generadas_en_memoria": True,
        },
        "limites": [
            "Medición local secuencial con una sola sesión; no se ensaya concurrencia.",
            "Incluye WSGI, consulta y serialización; excluye red, TLS y navegador.",
            "Solo primera página sin filtros; no representa todos los tamaños o consultas.",
            "Respaldo sobre datos estables sintéticos, sin escrituras concurrentes.",
            "No se prueba copia de session.key, ACL ni recuperación del equipo original.",
            "La duración medida no constituye un RTO garantizado para producción.",
        ],
    }


def main() -> None:
    """Guarda evidencia JSON reproducible y termina con error si una comprobación falla."""
    result = verify_operation()
    output = ROOT / "docs" / "evidencias" / "11_operacion.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
