"""Contratos y reglas independientes de la web y de la persistencia."""


def validar_incidente(
    asunto: str, descripcion: str, prioridad: str = "media"
) -> dict[str, str]:
    """Normaliza un incidente y devuelve sus campos; lanza ValueError si no cumple HU-01."""
    if not isinstance(asunto, str) or not isinstance(descripcion, str):
        raise ValueError("Asunto y descripción deben ser texto")
    asunto = asunto.strip()
    descripcion = descripcion.strip()
    if not 3 <= len(asunto) <= 120:
        raise ValueError("El asunto debe tener entre 3 y 120 caracteres")
    if not 10 <= len(descripcion) <= 2000:
        raise ValueError("La descripción debe tener entre 10 y 2000 caracteres")
    if not isinstance(prioridad, str) or prioridad not in ("baja", "media", "alta", "critica"):
        raise ValueError("Prioridad inválida")
    return {"asunto": asunto, "descripcion": descripcion, "prioridad": prioridad}
