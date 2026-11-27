"""Reglas de acceso y ciclo de vida compartidas por web y API."""

from .db import get_db
from .domain import PRIORIDADES, TRANSICIONES, _texto, validar_incidente


class DomainError(Exception):
    """Error controlado con mensaje público y estado HTTP."""

    def __init__(self, message: str, status: int = 400):
        super().__init__(message)
        self.status = status


def require_role(actor, *roles) -> None:
    """Exige un rol del servidor; lanza DomainError 403 si no está permitido."""
    if actor["role"] not in roles:
        raise DomainError("Operación no permitida para este rol", 403)


def get_ticket(actor, ticket_id: int):
    """Devuelve ticket visible al actor; 404 si no existe o pertenece a otro solicitante."""
    ticket = get_db().execute("SELECT * FROM tickets WHERE id=?", (ticket_id,)).fetchone()
    if ticket is None or (
        actor["role"] == "solicitante" and ticket["solicitante_id"] != actor["id"]
    ):
        raise DomainError("Incidente no encontrado", 404)
    return dict(ticket)


def list_tickets(actor, estado="", prioridad="", q="", page=1):
    """Lista hasta 25 tickets visibles con filtros; lanza ValueError si son inválidos."""
    if estado and estado not in ("abierto", "en_progreso", "resuelto", "cerrado"):
        raise ValueError("Estado inválido")
    if prioridad and prioridad not in PRIORIDADES:
        raise ValueError("Prioridad inválida")
    if not isinstance(q, str) or len(q) > 120 or type(page) is not int or not 1 <= page <= 1000000:
        raise ValueError("Búsqueda o página inválida")
    rows = (
        get_db()
        .execute(
            """SELECT * FROM tickets
        WHERE (? != 'solicitante' OR solicitante_id=?)
        AND (?='' OR estado=?) AND (?='' OR prioridad=?)
        AND (?='' OR instr(lower(asunto),lower(?))>0)
        ORDER BY id DESC LIMIT 25 OFFSET ?""",
            (
                actor["role"],
                actor["id"],
                estado,
                estado,
                prioridad,
                prioridad,
                q,
                q,
                (page - 1) * 25,
            ),
        )
        .fetchall()
    )
    return [dict(row) for row in rows]


def create_ticket(actor, data) -> dict:
    """Valida y persiste HU-01 más evento atómico; devuelve ticket o lanza error de contrato."""
    require_role(actor, "solicitante", "coordinador")
    fields = validar_incidente(
        data.get("asunto"), data.get("descripcion"), data.get("prioridad", "media")
    )
    db = get_db()
    with db:
        result = db.execute(
            "INSERT INTO tickets(asunto,descripcion,prioridad,solicitante_id) VALUES (?,?,?,?)",
            (fields["asunto"], fields["descripcion"], fields["prioridad"], actor["id"]),
        )
        ticket_id = result.lastrowid
        db.execute(
            "INSERT INTO events(ticket_id,actor_id,accion,detalle) VALUES (?,?,'creado',?)",
            (ticket_id, actor["id"], "Incidente registrado"),
        )
    return get_ticket(actor, ticket_id)


def update_ticket(actor, ticket_id: int, action: str, value, version) -> dict:
    """Actualiza con control de versión y auditoría; lanza 400/403/404/409 según contrato."""
    db = get_db()
    ticket = get_ticket(actor, ticket_id)
    if type(version) is not int or version < 1:
        raise ValueError("Se requiere una versión entera positiva")
    if ticket["estado"] == "cerrado":
        raise DomainError("Un incidente cerrado no admite cambios", 409)
    # Las columnas se seleccionan de constantes internas, nunca de texto del usuario.
    resolution = ticket["resolucion"]
    if action == "prioridad":
        require_role(actor, "coordinador")
        if not isinstance(value, str) or value not in PRIORIDADES:
            raise ValueError("Prioridad inválida")
        column = "prioridad"
    elif action == "asignacion":
        require_role(actor, "coordinador")
        if type(value) is not int:
            raise ValueError("El técnico debe ser un identificador entero")
        technician = db.execute(
            "SELECT id FROM users WHERE id=? AND role='tecnico'", (value,)
        ).fetchone()
        if technician is None:
            raise ValueError("El técnico seleccionado no existe")
        if ticket["estado"] == "resuelto":
            raise DomainError("No se puede reasignar un incidente resuelto", 409)
        column = "tecnico_id"
    elif action == "estado":
        require_role(actor, "tecnico", "coordinador")
        if actor["role"] == "tecnico" and ticket["tecnico_id"] != actor["id"]:
            raise DomainError("Solo el técnico asignado puede actualizar este incidente", 403)
        if not isinstance(value, str) or TRANSICIONES.get(ticket["estado"]) != value:
            raise DomainError("Transición de estado no permitida", 409)
        if value == "en_progreso" and ticket["tecnico_id"] is None:
            raise DomainError("Asigne un técnico antes de iniciar", 409)
        if value == "cerrado":
            require_role(actor, "coordinador")
        column = "estado"
    elif action == "resolucion":
        require_role(actor, "tecnico", "coordinador")
        if actor["role"] == "tecnico" and ticket["tecnico_id"] != actor["id"]:
            raise DomainError("Solo el técnico asignado puede resolver este incidente", 403)
        if ticket["estado"] != "en_progreso":
            raise DomainError("Solo se puede resolver un incidente en progreso", 409)
        resolution = _texto(value, "La resolución", 10, 2000)
        value, column = "resuelto", "estado"
    else:
        raise ValueError("Acción inválida")
    if action == "estado" and value == "resuelto":
        raise DomainError("Use resolución e indique la solución aplicada", 409)
    statements = {
        "prioridad": "UPDATE tickets SET prioridad=?,resolucion=?,version=version+1,"
        "updated_at=strftime('%Y-%m-%dT%H:%M:%SZ','now') WHERE id=? AND version=?",
        "tecnico_id": "UPDATE tickets SET tecnico_id=?,resolucion=?,version=version+1,"
        "updated_at=strftime('%Y-%m-%dT%H:%M:%SZ','now') WHERE id=? AND version=?",
        "estado": "UPDATE tickets SET estado=?,resolucion=?,version=version+1,"
        "updated_at=strftime('%Y-%m-%dT%H:%M:%SZ','now') WHERE id=? AND version=?",
    }
    with db:
        result = db.execute(statements[column], (value, resolution, ticket_id, version))
        if result.rowcount != 1:
            raise DomainError("Otro usuario modificó el incidente; recargue la página", 409)
        db.execute(
            "INSERT INTO events(ticket_id,actor_id,accion,detalle) VALUES (?,?,?,?)",
            (ticket_id, actor["id"], action, resolution if action == "resolucion" else str(value)),
        )
    return get_ticket(actor, ticket_id)


def history(actor, ticket_id: int) -> list:
    """Devuelve eventos ordenados solo después de autorizar el acceso al ticket."""
    get_ticket(actor, ticket_id)
    return [
        dict(row)
        for row in get_db()
        .execute(
            "SELECT e.*,u.username FROM events e JOIN users u ON e.actor_id=u.id "
            "WHERE ticket_id=? ORDER BY e.id",
            (ticket_id,),
        )
        .fetchall()
    ]
