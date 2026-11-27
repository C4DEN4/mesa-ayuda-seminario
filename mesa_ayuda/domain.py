"""Contratos y reglas independientes de la web y de la persistencia."""

PRIORIDADES = ("baja", "media", "alta", "critica")
TRANSICIONES = {"abierto": "en_progreso", "en_progreso": "resuelto", "resuelto": "cerrado"}


def _texto(valor: str, campo: str, minimo: int, maximo: int) -> str:
    """Recorta texto y comprueba límites inclusivos; lanza ValueError si falla."""
    if not isinstance(valor, str):
        raise ValueError(f"{campo} debe ser texto")
    valor = valor.strip()
    if not minimo <= len(valor) <= maximo:
        raise ValueError(f"{campo} debe tener entre {minimo} y {maximo} caracteres")
    return valor


def validar_incidente(
    asunto: str, descripcion: str, prioridad: str = "media"
) -> dict[str, str]:
    """Normaliza un incidente y devuelve sus campos; lanza ValueError si no cumple HU-01."""
    asunto = _texto(asunto, "El asunto", 3, 120)
    descripcion = _texto(descripcion, "La descripción", 10, 2000)
    if not isinstance(prioridad, str) or prioridad not in PRIORIDADES:
        raise ValueError("Prioridad inválida")
    return {"asunto": asunto, "descripcion": descripcion, "prioridad": prioridad}
