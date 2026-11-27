# Documento de diseño del proyecto final

Estudiante: David Juliam Cadena Barrera  
Proyecto: Mesa de ayuda para gestionar incidentes técnicos  
Versión y fecha: 1.0, 2026-11-26

## 1 Contexto y atributos de calidad

El sistema registra y sigue incidentes de una pequeña organización mediante navegador. Para dimensionar el prototipo se supone una sola máquina, un proceso Waitress, 1000 tickets de prueba y hasta 5 usuarios demo concurrentes; son hipótesis técnicas, no datos de entrevista. No se ha fijado un presupuesto real. Desarrollador: un estudiante con asistencia de Codex. El tráfico de demostración permanece en loopback y no requiere servicios externos en ejecución.

Pesos de 1 a 5. Los atributos se apoyan en RNF de semana 3; costo y crecimiento dependen de supuestos que se deben validar en P-04. Puntajes comparativos son juicio de diseño, no benchmark.

| Atributo | Peso | Apoyo |
| --- | --- | --- |
| Protección de acceso | 5 | RNF-01 y RNF-04; N-07 |
| Mantenibilidad y pruebas | 5 | RNF-05; criterio de comprobación S2 |
| Costo y operación local | 4 | Prototipo para pequeña organización; supuesto ADR |
| Consistencia y trazabilidad | 4 | RNF-03; N-06 |
| Crecimiento multiusuario | 2 | RNF-02; volumen pendiente P-04 |

## 2 Alternativas y matriz ponderada

Alternativa A: aplicación web modular Flask, plantillas Jinja, API JSON y SQLite en una sola máquina. Reutiliza las reglas para web y API. Tiene pocas piezas de despliegue y transacciones locales; el servidor único limita la disponibilidad y la escritura concurrente.
Alternativa B: aplicación Flask similar con PostgreSQL separado. Conserva simplicidad del código y aumenta capacidad de concurrencia. Exige instalar, proteger, respaldar y monitorear otro servicio; conviene si se confirma una carga multiusuario mayor.
Alternativa C: frontend separado y servicios de identidad, tickets y eventos con base relacional. Permite evolución y escalado independientes. Aumenta contratos, despliegues, redes y observabilidad sin una necesidad confirmada para esta mesa de ayuda académica.

| Atributo | Peso | A | B | C |
| --- | --- | --- | --- | --- |
| Protección de acceso | 5 | 4 | 4 | 3 |
| Mantenibilidad y pruebas | 5 | 5 | 4 | 2 |
| Costo y operación local | 4 | 5 | 3 | 1 |
| Consistencia y trazabilidad | 4 | 4 | 5 | 3 |
| Crecimiento multiusuario | 2 | 2 | 5 | 5 |
| Total | 20 | 85 | 82 | 51 |

Elegimos la alternativa A porque facilita mantener, probar y operar el prototipo y conserva trazabilidad transaccional; sacrificamos capacidad de escritura concurrente y alta disponibilidad. La decisión está limitada al alcance local.

Sensibilidad: si el peso de crecimiento sube de 2 a 3, A obtiene 87 y B 87; con peso 4, A obtiene 89 y B 92. El ganador puede cambiar. Pregunta al cliente: ¿cuántas personas registrarán o actualizarán casos simultáneamente y habrá varias sedes?

## 3 Diagramas C4

### Contexto

![Contexto](contexto.png)

```mermaid
C4Context
title Mesa de ayuda contexto
Person(sol, "Solicitante", "Registra y consulta sus casos")
Person(tec, "Técnico", "Atiende casos asignados")
Person(coor, "Coordinador", "Prioriza asigna y cierra")
System(mesa, "Mesa de ayuda", "Gestiona incidentes técnicos")
Rel(sol, mesa, "Registra y consulta", "HTTP local HTML JSON")
Rel(tec, mesa, "Inicia y resuelve", "HTTP local HTML JSON")
Rel(coor, mesa, "Prioriza asigna y cierra", "HTTP local HTML JSON")
```

Revisión del borrador: los tres roles se distinguen por responsabilidad; las citas y la propuesta no confirman sus permisos. ChatGPT y GitHub se excluyen como dependencias de ejecución. No existe un sistema externo funcional en esta versión.

### Contenedores

![Contenedores](contenedores.png)

```mermaid
C4Container
title Mesa de ayuda contenedores
Person(user, "Usuarios", "Solicitante técnico coordinador")
System_Boundary(mesa, "Mesa de ayuda") {
  Container(web, "Aplicación web", "Python Flask Jinja Waitress", "Vistas API reglas y autenticación")
  ContainerDb(db, "Persistencia", "SQLite", "Usuarios tickets eventos e intentos de acceso")
}
Rel(user, web, "Consulta y actualiza incidentes", "HTTP local HTML JSON")
Rel(web, db, "Lee y escribe en transacciones", "sqlite3 SQL parametrizado")
```

Revisión del borrador: app.py, service.py y domain.py son módulos del mismo proceso, no microservicios. Jinja y CSS tampoco constituyen despliegues separados. SQLite está dentro del límite del sistema y se accede con sqlite3 y parámetros.

## 4 ADR principal

| Parte | Contenido |
| --- | --- |
| Título | ADR-001 Aplicación web modular en un proceso con SQLite |
| Estado | Aceptada para el prototipo técnico; validación del dimensionamiento con cliente pendiente. |
| Contexto | Proyecto académico de un desarrollador sobre una pequeña organización. Supuesto de diseño: un proceso local, 1000 tickets de prueba y hasta 5 usuarios de demostración concurrentes; no son cifras declaradas por el cliente. Datos sintéticos. El objetivo es registrar y seguir incidentes con pruebas y costos de operación reducidos. |
| Decisión | Aplicación Flask con vistas Jinja y API JSON, reglas en service.py y validaciones en domain.py. SQLite conserva usuarios, tickets, eventos e intentos. Waitress sirve el proceso en loopback. La base y la clave de sesión quedan fuera del repositorio. |
| Alternativas consideradas | B: Flask y PostgreSQL se descarta por servicio adicional, administración y configuración para la demo. C: frontend separado y microservicios se descarta por despliegues múltiples y contratos de red sin necesidad confirmada. Ambas permiten más escala, pero no justifican su costo en el alcance actual. |
| Consecuencias | Positivas: instalación menor, transacciones locales, prueba aislada y trazabilidad en un solo repositorio. Negativas: escritura concurrente limitada, backups y retención manuales, servidor único y sin alta disponibilidad. Revisar si P-04 exige varias sedes o carga sostenida; migrar repositorio SQL a PostgreSQL y desplegar HTTPS con operación formal. |
| Uso de IA | Codex elaboró alternativas, matriz y diagramas. La revisión cruzó nombres de tablas y rutas con el código, mantuvo las decisiones de seguridad y excluyó servicios externos no pedidos. El estudiante debe revisar y asumir la decisión antes de sustentar. |

## 5 Modelo de datos

| Entidad | Atributos | Relaciones |
| --- | --- | --- |
| users | id PK; username UNIQUE; password_hash; role | 1 usuario a 0..N tickets solicitados; 1 técnico a 0..N tickets asignados; 1 usuario a 0..N events. |
| tickets | id PK; asunto; descripcion; prioridad; estado; solicitante_id FK users; tecnico_id FK users nullable; resolucion; created_at; updated_at; version | Cada ticket tiene 1 solicitante y 0..1 técnico; 1 ticket a 1..N events en flujos de aplicación. |
| events | id PK; ticket_id FK tickets; actor_id FK users; accion; detalle; created_at | Cada evento pertenece a 1 ticket y tiene 1 actor. No admite edición mediante la API. |
| login_attempts | origin; attempted_at; índice por origin y attempted_at | Sin relación funcional con tickets. Tabla técnica efímera de límite de intentos; sin PK explícita en el esquema SQLite. |

Reglas: username es único; role y estados tienen CHECK. tecnico_id puede ser nulo antes de asignar. Las fechas se almacenan en UTC. La aplicación inserta el evento de creación en la misma transacción; la base por sí sola no impone que cada ticket tenga un evento. No se guardan correo, teléfono ni datos de pago.

## 6 API

La API usa sesión de navegador. Primero se abre GET /login para obtener CSRF, se envía POST /login como formulario y, tras autenticarse, GET /api/session entrega el nuevo csrf_token. Toda escritura JSON exige Content-Type application/json y X-CSRF-Token. Un CSRF ausente devuelve 400 antes de la autorización. Las actualizaciones exigen la versión entera vigente para detectar conflictos.

| Método | Ruta | Historia | Cuerpo o filtro | Estados |
| --- | --- | --- | --- | --- |
| GET | /api/session | HU-09 | No aplica | 200; 401 sin sesión |
| GET | /api/tickets | HU-02 HU-08 | ?estado=abierto&prioridad=alta&page=1 | 200 items y page; 400 filtros; 401 |
| POST | /api/tickets | HU-01 | {"asunto":"Sin red","descripcion":"Equipo sin conexión","prioridad":"media"} | 201 ticket; 400; 401; 403 |
| GET | /api/tickets/1 | HU-02 | No aplica | 200; 401; 404 inexistente o ajeno |
| PATCH | /api/tickets/1/prioridad | HU-03 | {"valor":"alta","version":1} | 200; 400; 401; 403; 404; 409 |
| PATCH | /api/tickets/1/asignacion | HU-04 | {"valor":2,"version":2} | 200; 400 técnico; 401; 403; 404; 409 |
| PATCH | /api/tickets/1/estado | HU-05 HU-06 | {"valor":"en_progreso","version":3} | 200; 400; 401; 403; 404; 409 transición |
| PATCH | /api/tickets/1/resolucion | HU-05 | {"valor":"Se restableció la red","version":4} | 200 resuelto; 400; 401; 403; 404; 409 |
| GET | /api/tickets/1/historial | HU-07 | No aplica | 200 items; 401; 404 |

Errores adicionales de transporte: 413 cuerpo superior a 16 KiB; 415 JSON sin tipo de contenido; 429 intentos de acceso; 503 almacenamiento no disponible. No hay registro público.

## 7 Uso de IA

# Registro de instrucciones de diseño

David Juliam Cadena Barrera · Mesa de ayuda para gestionar incidentes técnicos · 2026-11-26

Registro de instrucciones de trabajo formuladas y aplicadas por Codex en esta generación. No representa una entrevista ni un historial de mensajes enviados manualmente por el estudiante. Las decisiones documentadas requieren su revisión.

## P4-01 Alternativas

**Herramienta:** Codex en modo agente.

**Instrucción exacta de trabajo:** Rol: arquitecto. Contexto: requisitos HU-01 a HU-09 de una mesa de ayuda académica. Tarea: comparar A Flask SQLite local, B Flask PostgreSQL y C frontend separado y microservicios. Formato: descripción y matriz ponderada. Restricciones: pesos de RNF o supuestos explícitos; no inventes presupuesto ni usuarios del cliente.

**Resumen de la respuesta:** Tres alternativas y cinco atributos con pesos de 2 a 5. A obtiene 85, B 82 y C 51 sobre 100. La ventaja de A depende del peso reducido de crecimiento.

**Qué se verificó:** Se recalculó suma peso por puntaje y se probó subir crecimiento de 2 a 3. Los pesos se enlazan con RNF o supuesto ADR.

**Problemas o límites:** El borrador declaró C = 50; el cálculo automático falló con AssertionError: [85, 82, 51]. Además, volumen y presupuesto no aparecen en S2.

**Qué se corrigió:** Se corrigió C a 51 sin alterar pesos ni puntajes. Evidencia en verificacion_matriz.json y verificar_matriz.py. Se conserva P-04 para validar dimensionamiento.

## P4-02 C4 coherente

**Herramienta:** Codex en modo agente.

**Instrucción exacta de trabajo:** Rol: arquitecto C4. Contexto: aplicación Flask monolítica con Jinja y SQLite. Tarea: producir contexto y contenedores con relaciones y protocolos. Formato: Mermaid C4 completo e imagen equivalente. Restricciones: no representar GitHub ni ChatGPT como dependencia de ejecución; no dividir módulos en contenedores desplegables.

**Resumen de la respuesta:** Contexto con tres roles y el sistema. Contenedores con aplicación Flask y SQLite dentro del límite del sistema. Las relaciones indican HTTP local y SQL parametrizado.

**Qué se verificó:** Se cotejaron los contenedores con app.py, service.py y db.py. Jinja y CSS pertenecen al mismo proceso Flask.

**Problemas o límites:** No hay integración externa en tiempo de ejecución. La IA usada para desarrollar no forma parte de la arquitectura desplegada.

**Qué se corrigió:** Se documentó ausencia de sistemas externos y se dejó HTTPS como requisito de un futuro acceso fuera de loopback.

## P4-03 Modelo de datos

**Herramienta:** Codex en modo agente.

**Instrucción exacta de trabajo:** Rol: modelador de datos. Contexto: esquema SCHEMA de db.py. Tarea: documentar entidades, atributos PK y FK y cardinalidades. Formato: tabla y reglas. Restricciones: no agregues correo, tarjeta ni datos sensibles; registra que login_attempts no tiene PK explícita.

**Resumen de la respuesta:** users, tickets y events representan el flujo funcional; login_attempts es soporte técnico. Se indican claves, unicidad del alias, técnico opcional y relación de eventos.

**Qué se verificó:** Comparación literal con CREATE TABLE, claves foráneas e índices. Se separó la cardinalidad de negocio de la restricción SQLite.

**Problemas o límites:** Una columna id inventada en login_attempts o una relación obligatoria del técnico contradice el esquema.

**Qué se corrigió:** Se documenta login_attempts sin PK explícita y tecnico_id nullable; no se declara una PK que el código no crea.

## P4-04 API y verificación

**Herramienta:** Codex en modo agente.

**Instrucción exacta de trabajo:** Rol: documentador de API. Contexto: rutas de app.py y permisos de service.py. Tarea: elaborar al menos cinco endpoints con historia origen, JSON y códigos. Formato: tabla y explicación de sesión CSRF y versión. Restricciones: valores concretos; no inventes token bearer ni API pública sin sesión.

**Resumen de la respuesta:** Nueve operaciones JSON trazadas a historias. Las escrituras usan sesión y X-CSRF-Token; los cambios requieren versión. Se documentan 400, 401, 403, 404, 409 y errores de transporte.

**Qué se verificó:** Se cotejó cada ruta y método con Flask. Se revisaron checks de rol, transición y versión del servicio.

**Problemas o límites:** El login es formulario web; GET /api/session no autentica ni recibe contraseña. No existe registro público ni token bearer.

**Qué se corrigió:** Se indicó el login /login y la rotación de CSRF tras autenticarse. La resolución usa su propia ruta y no un cambio directo a resuelto.


### Resumen

La IA propuso tres opciones y documentó sus costos de operación relativos. La opción elegida favorece un prototipo comprobable con pocas dependencias; no se trata de un resultado de rendimiento medido ni de una solución de alta disponibilidad.
Se descartan servicios externos y despliegues múltiples por mantenibilidad y operación local. PostgreSQL sigue siendo alternativa si la entrevista confirma una carga mayor. La sensibilidad de la matriz muestra que el resultado no es independiente de los supuestos.
La comprobación cruzó Mermaid, modelo y API con el código. Se aclaró que los módulos Python no son contenedores separados, que tecnico_id es opcional y que login_attempts no tiene id declarado. No se presenta una corrección hipotética como un fallo de producción observado.
El estudiante definió la idea en S2 y autorizó el trabajo y la publicación. Codex realizó el desarrollo y la documentación; las decisiones requieren lectura, validación y explicación por el estudiante antes de sustentar. La ausencia de entrevista y de dimensionamiento confirmado se mantiene como limitación, sin atribuirle una validación que no consta.