# Documento de requisitos del proyecto final

Seminario Inteligencia Artificial Aplicada al Ciclo de Vida del Software. Módulo 2, semana 3.

Estudiante: David Juliam Cadena Barrera

Proyecto: Mesa de ayuda para gestionar incidentes técnicos

Versión y fecha: 1.3, 2026-11-27

## 1. Introducción

Propósito: organizar los reportes de soporte de una pequeña organización en un prototipo web con registro, prioridad, responsable y seguimiento hasta el cierre. La referencia funcional es la propuesta aprobada para desarrollar, Actividad 2 de la semana 2, página 1.

Alcance: registrar y consultar tickets, asignar prioridad y técnico, avanzar el estado con resolución y cierre, filtrar la lista y conservar eventos. Incluye cuentas locales por rol como medida de seguridad. Quedan fuera notificaciones, adjuntos, inteligencia artificial en ejecución, SLA, recuperación automática de contraseña y despliegue público.

Cliente y datos: para este taller se plantea como usuario principal al responsable de soporte de una pequeña organización de servicios TIC. Los datos de tickets y personas serán ficticios. La propuesta no identifica una organización o cliente real ni aporta una entrevista con un cliente o un compañero. El Anexo A es un caso de trabajo simulado derivado de la propuesta; sus preguntas y respuestas son ficticias y sus citas se identifican como simuladas en la tabla de necesidades. No se registran fecha, duración ni autorización de grabación porque no se realizó esa entrevista. La entrevista con cliente o compañero exigida por la guía (P-01), de al menos 15 minutos, sigue pendiente.

Estado de validación: las funcionalidades centrales provienen de S2; roles, límites, secuencia de estados y objetivos técnicos son decisiones del prototipo que deben contrastarse con el cliente. La matriz indica esa derivación para que no se confunda una decisión de implementación con una necesidad confirmada.

## 2. Actores

| Actor | Qué hace en el sistema | Tipo |
| --- | --- | --- |
| Solicitante | Registra y consulta sus propios incidentes. | Persona |
| Técnico | Atiende casos asignados y registra resolución; puede consultar la cola. | Persona |
| Coordinador | Prioriza, asigna, resuelve y cierra. | Persona |

## 3. Necesidades con cita

Fuente documental: Actividad 2 de semana 2, página 1. Las citas de la tabla son fragmentos textuales de las respuestas simuladas del Anexo A, no declaraciones de una persona real ni evidencia de una entrevista realizada. Los identificadores A-01 a A-07 permiten comprobarlas. Las categorías directa y derivada se refieren a su relación con la propuesta S2; las necesidades y reglas adicionales siguen sujetas a validación mediante P-01.

| Id | Necesidad | Cita simulada del Anexo A | Tipo |
| --- | --- | --- | --- |
| N-01 | Registrar solicitudes en un lugar común | Cita simulada A-03: «Registrar el incidente y obtener un número» | Funcional directa |
| N-02 | Consultar el estado de cada incidente | Cita simulada A-03: «consultar su estado hasta el cierre» | Funcional directa |
| N-03 | Distinguir la urgencia de los incidentes | Cita simulada A-02: «Identificar cuáles son las más urgentes» | Funcional directa |
| N-04 | Identificar al responsable de atención | Cita simulada A-03: «asignar prioridad y responsable» | Funcional directa |
| N-05 | Seguir el caso hasta su cierre | Cita simulada A-03: «actualizar y cerrar el ticket» | Funcional directa |
| N-06 | Mantener trazabilidad de atención | Cita simulada A-05: «Querría que quedara un historial de eventos» | Derivada funcional |
| N-07 | Evitar exposición de información personal | Cita simulada A-06: «No usar información sensible ni datos reales de usuarios; solo datos de prueba.» | No funcional directa |

## 4. Historias de usuario y criterios de aceptación

Nueve historias para el prototipo. Los roles, límites y secuencia de estados son reglas de implementación derivadas que deben validarse mediante P-01 a P-04.

HU-01. Como solicitante, quiero registrar un incidente para obtener un número de seguimiento. Necesidad de origen: N-01.

HU-01-CA1. Escenario válido. Dado que demo.solicitante inició sesión, cuando registra asunto «Sin red», descripción «Equipo sin conexión» y prioridad media, entonces recibe 201, ID entero y estado abierto.

HU-01-CA2. Escenario de error. Dado el mismo solicitante, cuando registra un asunto vacío, entonces recibe 400 y no se guarda ningún ticket.

HU-02. Como solicitante, quiero consultar mis incidentes y su estado para conocer el avance de mis solicitudes. Necesidad de origen: N-02.

HU-02-CA1. Escenario válido. Dado que el ticket 1 pertenece a demo.solicitante, cuando consulta su detalle, entonces recibe 200 con asunto, prioridad y estado actual.

HU-02-CA2. Escenario de error. Dado que el ticket 2 pertenece a otro solicitante, cuando solicita su detalle, entonces recibe 404 y no obtiene sus datos.

HU-03. Como coordinador, quiero cambiar la prioridad de un incidente abierto para ordenar la atención según su urgencia. Necesidad de origen: N-03.

HU-03-CA1. Escenario válido. Dado ticket 1 abierto con versión 1, cuando el coordinador cambia prioridad a alta usando versión 1, entonces recibe 200 con prioridad alta y versión 2.

HU-03-CA2. Escenario de error. Dado el mismo ticket, cuando un solicitante intenta cambiar prioridad a alta, entonces recibe 403 y la prioridad no cambia.

HU-04. Como coordinador, quiero asignar un técnico a un incidente para dejar claro quién lo atiende. Necesidad de origen: N-04.

HU-04-CA1. Escenario válido. Dado ticket 1 abierto y un usuario técnico con ID 2, cuando el coordinador lo asigna con la versión vigente, entonces tecnico_id queda en 2 y aumenta la versión.

HU-04-CA2. Escenario de error. Dado ticket 1, cuando el coordinador intenta asignar al usuario solicitante ID 1, entonces recibe 400 y la asignación anterior se conserva.

HU-05. Como técnico asignado, quiero registrar el inicio y la resolución del incidente para informar el trabajo realizado. Necesidad de origen: N-05.

HU-05-CA1. Escenario válido. Dado ticket 1 asignado al técnico y en progreso, cuando registra resolución «Se restableció la configuración de red», entonces queda resuelto y guarda esa explicación.

HU-05-CA2. Escenario de error. Dado ticket 1 en progreso, cuando el técnico registra resolución «ok», entonces recibe 400, conserva en_progreso y no agrega un evento de resolución.

HU-06. Como coordinador, quiero cerrar un incidente resuelto para terminar su ciclo de atención. Necesidad de origen: N-05.

HU-06-CA1. Escenario válido. Dado ticket 1 resuelto con versión 4, cuando el coordinador cambia estado a cerrado con versión 4, entonces recibe 200, estado cerrado y versión 5.

HU-06-CA2. Escenario de error. Dado ticket 1 abierto, cuando el coordinador intenta cerrarlo directamente, entonces recibe 409 y conserva abierto.

HU-07. Como solicitante, quiero consultar el historial de mi incidente para reconocer los cambios de atención. Necesidad de origen: N-06.

HU-07-CA1. Escenario válido. Dado ticket 1 propio con creación y asignación registradas, cuando consulta historial, entonces recibe eventos en orden de ID con acción, alias y fecha UTC.

HU-07-CA2. Escenario de error. Dado ticket 2 ajeno, cuando el solicitante consulta su historial, entonces recibe 404 y no obtiene eventos.

HU-08. Como coordinador, quiero filtrar incidentes por estado y prioridad para encontrar los casos a atender. Necesidad de origen: N-02 y N-03.

HU-08-CA1. Escenario válido. Dado un ticket abierto de prioridad alta y otro cerrado de baja, cuando filtra estado abierto y prioridad alta, entonces la lista incluye solo el primero y hasta 25 resultados.

HU-08-CA2. Escenario de error. Dado un coordinador autenticado, cuando filtra prioridad «urgente», entonces recibe 400 sin resultados parciales.

HU-09. Como usuario autorizado, quiero iniciar y cerrar mi sesión para evitar que otra persona opere con mi cuenta. Necesidad de origen: N-07.

HU-09-CA1. Escenario válido. Dado un alias existente y contraseña válida de al menos 12 caracteres, cuando inicia sesión con CSRF válido, entonces recibe 302 al tablero y una sesión HttpOnly.

HU-09-CA2. Escenario de error. Dado un alias válido, cuando usa una contraseña incorrecta con CSRF válido, entonces recibe 401 con mensaje genérico y permanece sin acceso al tablero.

## 5. Requisitos no funcionales

Los objetivos de dimensionamiento y seguridad se derivan de N-06, N-07 y el criterio de verificación de S2. No son acuerdos de nivel de servicio confirmados por un cliente.

| Id | Requisito | Característica ISO/IEC 25010 | Cómo se verifica |
| --- | --- | --- | --- |
| RNF-01 | Un solicitante recibe 404 al consultar detalle o historial de un ticket ajeno; operaciones de coordinación reciben 403 si el rol es otro. | Seguridad | Pruebas de abuso de API y vistas; N-07. |
| RNF-02 | Una consulta paginada devuelve como máximo 25 tickets; objetivo local de menos de 2 s con 1000 tickets en la máquina de prueba. | Eficiencia de desempeño | Medir listado con 1000 registros; objetivo de dimensionamiento a validar, no medición declarada. |
| RNF-03 | Cada escritura de ticket y su evento se confirma en una misma transacción; una versión obsoleta devuelve 409 sin sobrescribir datos. | Fiabilidad | Pruebas de conflicto de versión y atomicidad; N-06. |
| RNF-04 | No se guarda contraseña en texto claro; se almacena scrypt con sal. Sesiones de 30 min y máximo 5 intentos por origen en 60 s. | Seguridad | Inspección de hash, caducidad y límite de intentos; N-07. |
| RNF-05 | La instalación en un entorno limpio ejecuta toda la suite mediante python -m pytest; Ruff E,F,B,S no presenta avisos no justificados. | Mantenibilidad | Pipeline y comprobación de instalación; criterio de verificación S2. |

## 6. Priorización y trazabilidad

### Priorización MoSCoW

Cada prioridad expresa el orden del prototipo; no significa que las funcionalidades Should o Could no se hayan construido.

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

Resumen: Must 5, Should 3, Could 1, Won’t 0. Porcentaje de Must: 5 / 9 × 100 = 55,56 %.

### Matriz de trazabilidad

| Necesidad | Historia | Criterio | Prueba prevista |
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

Todas las historias tienen origen. HU-07 e HU-09 son derivaciones; los valores técnicos de RNF-02 a RNF-05 son criterios del prototipo. La ejecución de pruebas se acredita en docs/evidencias, no en esta tabla de pruebas previstas.

## 7. Uso de IA

Codex, en modo agente, analizó los archivos de la carpeta suministrada y redactó esta especificación. La IA separó problema, actores, necesidades, historias, criterios y preguntas; también comparó la API y el esquema SQLite con las reglas documentadas. Las fichas anexas corresponden a instrucciones de generación aplicadas durante este trabajo, no a una entrevista ni a sesiones previas del estudiante.

El estudiante indicó que la idea debía tomarse de Actividad 2 de la semana 2, confirmó su nombre y autorizó el desarrollo y un repositorio público. No se atribuyen al estudiante revisiones, entrevistas ni ensayos que todavía no ha realizado. Su siguiente tarea es leer, validar y poder explicar las decisiones antes de la entrega académica.

La revisión detectó una omisión de evidencia: la propuesta no contiene una entrevista con cliente o compañero. La versión 1.3 conserva la propuesta S2 como fuente documental y usa el Anexo A solo como caso de trabajo simulado. La tabla de necesidades identifica expresamente sus citas simuladas y sus referencias A-01 a A-07. P-01 continúa pendiente; el caso simulado no constituye validación del cliente. Las notificaciones, el SLA y la clasificación automática por IA se mantienen fuera del alcance confirmado.

Las historias usan acciones observables y criterios con entradas concretas y errores. La priorización conserva cinco Must entre nueve historias. Los controles de roles, CSRF, hash y versión se incluyen como decisiones de seguridad y fiabilidad del prototipo. Esta separación permite revisar el alcance sin presentar supuestos como hechos del cliente.

## 8. Preguntas pendientes

| Id | Pregunta para el cliente | Relacionada con |
| --- | --- | --- |
| P-01 | Realizar entrevista de al menos 15 minutos con cliente o compañero y obtener autorización para grabar y usar la transcripción con IA. | Origen de todos los requisitos |
| P-02 | ¿Quién valida la prioridad y el cierre? ¿Son adecuados los roles solicitante, técnico y coordinador? | HU-03 a HU-06 y HU-09 |
| P-03 | ¿Son válidos los límites de texto, cuatro prioridades y estados abierto, en_progreso, resuelto y cerrado? | HU-01, HU-03, HU-05 |
| P-04 | ¿Cuántos usuarios concurrentes y tickets se esperan? ¿Se necesita acceso desde otras máquinas? | RNF-02 y ADR-001 |
| P-05 | ¿Cuál es el plazo de retención, cómo se solicita supresión de datos y quién responde por incidentes de seguridad? | N-07 y operación futura |
| P-06 | ¿Se requieren notificaciones, adjuntos, SLA o reapertura? No se implementan sin confirmación. | Fuera de alcance |

## Anexo A Caso de trabajo simulado derivado de la propuesta

Aclaración: este caso de trabajo contiene preguntas y respuestas ficticias derivadas del problema y del alcance de la propuesta S2. El personaje del caso simulado representa al responsable de soporte de una pequeña organización de servicios TIC; no es una persona entrevistada. No se realizó una entrevista ni existen fecha, duración o autorización de grabación. Los detalles sobre canales, roles e historial son hipótesis de trabajo. Todas las respuestas y las citas que se extraen de ellas se identifican como simuladas. La entrevista con cliente o compañero exigida por la guía, de al menos 15 minutos, y su autorización para grabar o usar la transcripción con IA siguen pendientes en P-01.

A-01 Pregunta simulada: ¿Cómo llegan hoy los reportes de soporte?

Respuesta simulada A-01: Por correo, por mensajes y a veces de palabra. No hay un lugar común, y por eso cuesta saber qué está pendiente.

A-02 Pregunta simulada: ¿Qué es lo más difícil de ese manejo?

Respuesta simulada A-02: Identificar cuáles son las más urgentes y saber quién está atendiendo cada caso. Falta seguimiento hasta el cierre.

A-03 Pregunta simulada: ¿Qué necesitaría que el sistema permitiera?

Respuesta simulada A-03: Registrar el incidente y obtener un número, consultar su estado hasta el cierre, asignar prioridad y responsable, y actualizar y cerrar el ticket.

A-04 Pregunta simulada: ¿Quién debería poder hacer qué?

Respuesta simulada A-04: El solicitante registra y consulta lo suyo. El técnico atiende los casos asignados y registra la resolución. El coordinador prioriza, asigna y cierra.

A-05 Pregunta simulada: ¿Qué pasa si algo se cambia sin avisar?

Respuesta simulada A-05: Querría que quedara un historial de eventos y que dos personas no sobrescribieran el mismo ticket por accidente.

A-06 Pregunta simulada: ¿Qué hay que cuidar con los datos?

Respuesta simulada A-06: No usar información sensible ni datos reales de usuarios; solo datos de prueba.

A-07 Pregunta simulada: ¿Qué no necesita por ahora?

Respuesta simulada A-07: Notificaciones, adjuntos, SLA ni recuperación automática de contraseña. Eso quedaría para más adelante.
