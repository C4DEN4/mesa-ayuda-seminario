# Mesa de ayuda

Prototipo académico basado en la propuesta de semana 2. El alcance inicial permite registrar,
consultar, priorizar, asignar y cerrar incidentes. La validación con cliente de semana 3 está pendiente.

## Funcionalidad de la semana 5

HU-01. Como solicitante quiero registrar un incidente para obtener un número de seguimiento.

Contrato: `validar_incidente(asunto: str, descripcion: str, prioridad: str = "media") -> dict[str, str]`.
Devuelve un diccionario nuevo con asunto y descripción recortados y prioridad validada.
No persiste datos ni modifica entradas. Admite asunto de 3 a 120 caracteres y descripción de
10 a 2000 después de quitar espacios exteriores. Prioridades: baja, media, alta y critica.
Rechaza tipos diferentes de str y límites inválidos con ValueError. No infiere urgencia con IA.

1. `validar_incidente("Sin red", "Equipo sin conexión")` devuelve
   `{"asunto": "Sin red", "descripcion": "Equipo sin conexión", "prioridad": "media"}`.
2. `validar_incidente("  VPN  ", "  No conecta la VPN  ", "alta")` devuelve
   `{"asunto": "VPN", "descripcion": "No conecta la VPN", "prioridad": "alta"}`.
3. `validar_incidente("", "Equipo sin conexión")` lanza ValueError.

Dado un solicitante autenticado y los datos del ejemplo 1, cuando registra el incidente,
entonces recibe 201, un identificador y estado abierto. Dado asunto vacío, cuando registra,
entonces recibe 400 y no se crea ningún ticket.

Ejecutar: `python -m pytest -v`.
