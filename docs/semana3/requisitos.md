# Documento de requisitos del proyecto final

Estudiante: David Juliam Cadena Barrera  
Proyecto: Mesa de ayuda para gestionar incidentes técnicos  
Versión y fecha: 1.0, 2026-11-26

## 1 Introducción

Propósito: organizar los reportes de soporte de una pequeña organización en un prototipo web con registro, prioridad, responsable y seguimiento hasta el cierre. La referencia funcional es la propuesta aprobada para desarrollar, Actividad 2 de la semana 2, página 1.

Alcance: registrar y consultar tickets, asignar prioridad y técnico, avanzar el estado con resolución y cierre, filtrar la lista y conservar eventos. Incluye cuentas locales por rol como medida de seguridad. Quedan fuera notificaciones, adjuntos, inteligencia artificial en ejecución, SLA, recuperación automática de contraseña y despliegue público.

Cliente previsto: responsable de soporte de una pequeña organización. La fuente disponible es la propuesta del proyecto, no una entrevista. No se ha aportado transcripción, fecha, duración, identidad de cliente ni autorización de grabación o de uso de su voz con IA. La entrevista exigida por la guía sigue pendiente; ninguna cita de este documento se presenta como declaración de un entrevistado.

Estado de validación: las funcionalidades centrales provienen de S2; roles, límites, secuencia de estados y objetivos técnicos son decisiones del prototipo que deben contrastarse con el cliente. La matriz indica esa derivación para que no se confunda una decisión de implementación con una necesidad confirmada.

## 2 Actores

| Actor | Acción | Tipo |
| --- | --- | --- |
| Solicitante | Registra y consulta sus tickets | Persona |
| Técnico | Atiende asignados | Persona |
| Coordinador | Prioriza asigna y cierra | Persona |

## 3 Necesidades con cita

Fuente: Actividad 2 S2, página 1; no es entrevista.

| Id | Necesidad | Cita propuesta S2 | Tipo |
| --- | --- | --- | --- |
| N-01 | Registrar solicitudes en un lugar común | «registrar incidentes» | Funcional directa |
| N-02 | Consultar el estado de cada incidente | «consultar su estado hasta el cierre» | Funcional directa |
| N-03 | Distinguir la urgencia de los incidentes | «dificultades para identificar las más urgentes» | Funcional directa |
| N-04 | Identificar al responsable de atención | «asignar prioridad y responsable» | Funcional directa |
| N-05 | Seguir el caso hasta su cierre | «actualiza y cierra tickets correctamente» | Funcional directa |
| N-06 | Mantener trazabilidad de atención | «falta de seguimiento» | Derivada funcional |
| N-07 | Evitar exposición de información personal | «No utilizaré información sensible ni datos reales de usuarios» | No funcional directa |

## 4 Historias de usuario y criterios de aceptación

### HU-01
Como solicitante, quiero registrar un incidente para obtener un número de seguimiento. Origen: N-01.
- HU-01-CA1: Dado que demo.solicitante inició sesión, cuando registra asunto «Sin red», descripción «Equipo sin conexión» y prioridad media, entonces recibe 201, ID entero y estado abierto.
- HU-01-CA2 error: Dado el mismo solicitante, cuando registra un asunto vacío, entonces recibe 400 y no se guarda ningún ticket.

### HU-02
Como solicitante, quiero consultar mis incidentes y su estado para conocer el avance de mis solicitudes. Origen: N-02.
- HU-02-CA1: Dado que el ticket 1 pertenece a demo.solicitante, cuando consulta su detalle, entonces recibe 200 con asunto, prioridad y estado actual.
- HU-02-CA2 error: Dado que el ticket 2 pertenece a otro solicitante, cuando solicita su detalle, entonces recibe 404 y no obtiene sus datos.

### HU-03
Como coordinador, quiero cambiar la prioridad de un incidente abierto para ordenar la atención según su urgencia. Origen: N-03.
- HU-03-CA1: Dado ticket 1 abierto con versión 1, cuando el coordinador cambia prioridad a alta usando versión 1, entonces recibe 200 con prioridad alta y versión 2.
- HU-03-CA2 error: Dado el mismo ticket, cuando un solicitante intenta cambiar prioridad a alta, entonces recibe 403 y la prioridad no cambia.

### HU-04
Como coordinador, quiero asignar un técnico a un incidente para dejar claro quién lo atiende. Origen: N-04.
- HU-04-CA1: Dado ticket 1 abierto y un usuario técnico con ID 2, cuando el coordinador lo asigna con la versión vigente, entonces tecnico_id queda en 2 y aumenta la versión.
- HU-04-CA2 error: Dado ticket 1, cuando el coordinador intenta asignar al usuario solicitante ID 1, entonces recibe 400 y la asignación anterior se conserva.

### HU-05
Como técnico asignado, quiero registrar el inicio y la resolución del incidente para informar el trabajo realizado. Origen: N-05.
- HU-05-CA1: Dado ticket 1 asignado al técnico y en progreso, cuando registra resolución «Se restableció la configuración de red», entonces queda resuelto y guarda esa explicación.
- HU-05-CA2 error: Dado ticket 1 en progreso, cuando el técnico registra resolución «ok», entonces recibe 400, conserva en_progreso y no agrega un evento de resolución.

### HU-06
Como coordinador, quiero cerrar un incidente resuelto para terminar su ciclo de atención. Origen: N-05.
- HU-06-CA1: Dado ticket 1 resuelto con versión 4, cuando el coordinador cambia estado a cerrado con versión 4, entonces recibe 200, estado cerrado y versión 5.
- HU-06-CA2 error: Dado ticket 1 abierto, cuando el coordinador intenta cerrarlo directamente, entonces recibe 409 y conserva abierto.

### HU-07
Como solicitante, quiero consultar el historial de mi incidente para reconocer los cambios de atención. Origen: N-06.
- HU-07-CA1: Dado ticket 1 propio con creación y asignación registradas, cuando consulta historial, entonces recibe eventos en orden de ID con acción, alias y fecha UTC.
- HU-07-CA2 error: Dado ticket 2 ajeno, cuando el solicitante consulta su historial, entonces recibe 404 y no obtiene eventos.

### HU-08
Como coordinador, quiero filtrar incidentes por estado y prioridad para encontrar los casos a atender. Origen: N-02 y N-03.
- HU-08-CA1: Dado un ticket abierto de prioridad alta y otro cerrado de baja, cuando filtra estado abierto y prioridad alta, entonces la lista incluye solo el primero y hasta 25 resultados.
- HU-08-CA2 error: Dado un coordinador autenticado, cuando filtra prioridad «urgente», entonces recibe 400 sin resultados parciales.

### HU-09
Como usuario autorizado, quiero iniciar y cerrar mi sesión para evitar que otra persona opere con mi cuenta. Origen: N-07.
- HU-09-CA1: Dado un alias existente y contraseña válida de al menos 12 caracteres, cuando inicia sesión con CSRF válido, entonces recibe 302 al tablero y una sesión HttpOnly.
- HU-09-CA2 error: Dado un alias válido, cuando usa una contraseña incorrecta con CSRF válido, entonces recibe 401 con mensaje genérico y permanece sin acceso al tablero.

## 5 Requisitos no funcionales

| Id | Requisito | Característica | Verificación |
| --- | --- | --- | --- |
| RNF-01 | Un solicitante recibe 404 al consultar detalle o historial de un ticket ajeno; operaciones de coordinación reciben 403 si el rol es otro. | Seguridad | Pruebas de abuso de API y vistas; N-07. |
| RNF-02 | Una consulta paginada devuelve como máximo 25 tickets; objetivo local de menos de 2 s con 1000 tickets en la máquina de prueba. | Eficiencia de desempeño | Medir listado con 1000 registros; objetivo de dimensionamiento a validar, no medición declarada. |
| RNF-03 | Cada escritura de ticket y su evento se confirma en una misma transacción; una versión obsoleta devuelve 409 sin sobrescribir datos. | Fiabilidad | Pruebas de conflicto de versión y atomicidad; N-06. |
| RNF-04 | No se guarda contraseña en texto claro; se almacena scrypt con sal. Sesiones de 30 min y máximo 5 intentos por origen en 60 s. | Seguridad | Inspección de hash, caducidad y límite de intentos; N-07. |
| RNF-05 | La instalación en un entorno limpio ejecuta toda la suite mediante python -m pytest; Ruff E,F,B,S no presenta avisos no justificados. | Mantenibilidad | Pipeline y comprobación de instalación; criterio de verificación S2. |

## 6 Priorización y trazabilidad

| Historia | Prioridad | Razón |
| --- | --- | --- |
| HU-01 | Must | Permite iniciar cada atención. |
| HU-02 | Must | El seguimiento es objetivo central de S2. |
| HU-03 | Must | La propuesta exige priorización. |
| HU-04 | Must | La propuesta exige responsable. |
| HU-05 | Should | Aporta detalle al seguimiento. |
| HU-06 | Must | El cierre está explícito en S2. |
| HU-07 | Should | Reduce la falta de seguimiento. |
| HU-08 | Could | Mejora consulta sin bloquear el flujo principal. |
| HU-09 | Should | Decisión de seguridad derivada, pendiente de validar. |

5 Must / 9 historias = 55,56 %. Should 3 y Could 1.

| Origen | Historia o RNF | Criterios | Prueba prevista |
| --- | --- | --- | --- |
| N-01 | HU-01 | HU-01-CA1 y CA2 | Crear ticket y evento; rechazar asunto vacío. |
| N-02 | HU-02 | HU-02-CA1 y CA2 | Listar y consultar propios; ocultar ajenos con 404. |
| N-03 | HU-03 | HU-03-CA1 y CA2 | Cambiar prioridad como coordinador; negar solicitante. |
| N-04 | HU-04 | HU-04-CA1 y CA2 | Asignar técnico; rechazar solicitante como responsable. |
| N-05 | HU-05 | HU-05-CA1 y CA2 | Resolver en progreso; rechazar solución de 2 caracteres. |
| N-05 | HU-06 | HU-06-CA1 y CA2 | Cerrar resuelto; rechazar cierre desde abierto. |
| N-06 | HU-07 | HU-07-CA1 y CA2 | Consultar eventos ordenados; negar historial ajeno. |
| N-02 y N-03 | HU-08 | HU-08-CA1 y CA2 | Filtrar estado y prioridad; rechazar prioridad inválida. |
| N-07 | HU-09 | HU-09-CA1 y CA2 | Autenticar y cerrar sesión; rechazar contraseña inválida. |
| N-07 | RNF-01 y RNF-04 | Acceso ajeno, hash y sesión | Pruebas de abuso y revisión de configuración. |
| N-06 | RNF-03 | Atomicidad y versión | Pruebas de conflicto y rollback. |
| Criterio S2 | RNF-02 y RNF-05 | Volumen y mantenibilidad | Medición de 1000 tickets y pipeline. |

## 7 Uso de IA

Codex, en modo agente, analizó los archivos de la carpeta suministrada y redactó esta especificación. La IA separó problema, actores, necesidades, historias, criterios y preguntas; también comparó la API y el esquema SQLite con las reglas documentadas. Las fichas anexas corresponden a instrucciones de generación aplicadas durante este trabajo, no a una entrevista ni a sesiones previas del estudiante.

El estudiante indicó que la idea debía tomarse de Actividad 2 de la semana 2, confirmó su nombre y autorizó el desarrollo y un repositorio público. No se atribuyen al estudiante revisiones, entrevistas ni ensayos que todavía no ha realizado. Su siguiente tarea es leer, validar y poder explicar las decisiones antes de la entrega académica.

La revisión detectó una omisión de evidencia: la propuesta no contiene las citas de una entrevista requeridas por la semana 3. Se corrigió el tratamiento de la fuente: se citaron fragmentos de la propuesta y se dejó la entrevista como pendiente. También se evitó elevar a requisitos confirmados las notificaciones, el SLA y la clasificación automática por IA, que no aparecen en la propuesta.

Las historias usan acciones observables y criterios con entradas concretas y errores. La priorización conserva cinco Must entre nueve historias. Los controles de roles, CSRF, hash y versión se incluyen como decisiones de seguridad y fiabilidad del prototipo. Esta separación permite revisar el alcance sin presentar supuestos como hechos del cliente.

## 8 Preguntas pendientes

| Id | Pregunta o acción | Relación |
| --- | --- | --- |
| P-01 | Realizar entrevista de al menos 15 minutos con cliente o compañero y obtener autorización para grabar y usar la transcripción con IA. | Origen de todos los requisitos |
| P-02 | ¿Quién valida la prioridad y el cierre? ¿Son adecuados los roles solicitante, técnico y coordinador? | HU-03 a HU-06 y HU-09 |
| P-03 | ¿Son válidos los límites de texto, cuatro prioridades y estados abierto, en_progreso, resuelto y cerrado? | HU-01, HU-03, HU-05 |
| P-04 | ¿Cuántos usuarios concurrentes y tickets se esperan? ¿Se necesita acceso desde otras máquinas? | RNF-02 y ADR-001 |
| P-05 | ¿Cuál es el plazo de retención, cómo se solicita supresión de datos y quién responde por incidentes de seguridad? | N-07 y operación futura |
| P-06 | ¿Se requieren notificaciones, adjuntos, SLA o reapertura? No se implementan sin confirmación. | Fuera de alcance |