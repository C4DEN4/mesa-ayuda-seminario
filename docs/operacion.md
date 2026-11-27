# Plan de operación de la mesa de ayuda

El responsable de operación administra el equipo, sus cuentas y las copias de seguridad. El coordinador
gestiona prioridad, asignación y cierre; el técnico atiende los tickets asignados; el solicitante consulta
sus propios reportes. Estos roles del prototipo deben ser validados con el cliente antes de uso real.

## Rutina de operación

| Frecuencia | Actividad | Criterio y evidencia |
|---|---|---|
| En cada arranque | Comprobar `/health` y acceso local | HTTP 200 y estado ok; fecha y commit en registro operativo |
| Cada jornada de uso | Revisar abiertos y en progreso | Tickets sin responsable revisados por coordinador |
| Diariamente si hay cambios | Respaldar con el servidor detenido | Copia de instance/ en ubicación restringida fuera de Git |
| Semanalmente | Revisar errores y cuentas | Sin cuentas innecesarias; errores investigados sin copiar datos sensibles |
| Antes de actualizar | Pruebas, linter, auditoría y respaldo | Pipeline y ejecución local del commit elegido |
| Mensualmente | Ensayar restauración en otra carpeta | Base abierta, conteos coherentes e historial de ticket de muestra |

## Respaldo y recuperación

Para esta versión local: detener el proceso, copiar completa la carpeta `instance/` a almacenamiento
controlado y reiniciar. Conservar base SQLite y clave de sesión, con permisos del sistema operativo limitados
al operador. Las copias no se añaden a Git. Con el servidor activo se debe usar la API de backup de SQLite,
en vez de copiar un archivo mientras puede estar escribiéndose.

Para recuperar, detener la aplicación, restaurar la copia en una carpeta aislada y ejecutar `/health`.
Comprobar conteos de tickets y eventos y verificar un caso conocido. Arrancar el servicio original solo
después de comprobar la copia. Registrar fecha, versión, quién operó y resultado. Objetivos propuestos:
RPO de una jornada y RTO de una hora, sujetos a un ensayo real; no se presentan como tiempos medidos.

El [ensayo automatizado aislado](evidencias/11_operacion.json) sí verificó la mecánica de una copia
SQLite: 1000 tickets y 1000 eventos restaurados, integridad `ok`, primera página idéntica e historial de
muestra recuperado. Copiar, reabrir y validar tardó 0,1553794 s en la máquina de prueba. No incluye
recuperar el equipo, `session.key`, permisos o una base con escrituras concurrentes; no sustituye el
ensayo de recuperación operativo. El script reproducible está en [verificar_operacion.py](../scripts/verificar_operacion.py).

## Incidentes operativos

- 503 en `/health`: revisar disponibilidad y permisos de la base; no publicar trazas ni rutas en la interfaz.
- Bloqueo de escritura SQLite: comprobar que no haya procesos duplicados o una copia externa concurrente.
- 409 al actualizar un ticket: recargar y revisar la modificación de otro usuario antes de reintentar.
- 429 en autenticación: esperar un minuto; revisar el origen si persiste. No se deben deshabilitar controles
  para una demostración sin documentarlo ni cambiar las pruebas.
- Sospecha de exposición de una credencial: retirar acceso, cambiar la credencial y revisar alcance. Borrar
  un archivo en un commit nuevo no elimina su exposición en el historial.
- Pérdida de la clave de sesión: genera cierre de sesiones al reemplazarla; planificar la recuperación y
  pedir nuevo inicio de sesión. No afecta los hashes de contraseña de la base.

## Datos, conservación y límites

La demo usa datos sintéticos. No escribir contraseñas, documentos de identidad, teléfonos, información
de salud ni datos de clientes en los tickets. Para usar datos reales, la organización debe definir finalidad,
autorización, responsable, canal de derechos del titular y periodo de conservación; aún no están aprobados.
El historial conserva acciones del servicio y no constituye un log a prueba de manipulación del operador
de la base. No hay correos automáticos, SLA, adjuntos, IA de priorización ni copias remotas programadas.

## Registro operativo sugerido

| Fecha | Commit | Operación | Resultado | Responsable |
|---|---|---|---|---|

El registro se completa al realizar cada operación. No se incluyen filas ficticias como si fueran eventos reales.
