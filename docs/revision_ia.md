# Segunda revisión de código con IA

Proyecto: Mesa de ayuda para gestionar incidentes técnicos  
Autor del proyecto: David Juliam Cadena Barrera  
Fecha: 2026-11-26  
Herramienta: Codex, agente de revisión y pruebas  
Estado revisado: `a351f9c`  
Resultado final y commits de corrección: [revision_seguridad.md](../revision_seguridad.md)

Esta revisión cubre el backend Flask, las consultas SQLite, el ciclo de vida de los
incidentes y las vistas web. La evidencia de la primera ejecución completa es
[04_revision_inicial.txt](evidencias/04_revision_inicial.txt): 60 pruebas aprobadas y
4 fallidas de un total de 64. Los fallos se reprodujeron con entradas HTTP; no se
introdujeron errores deliberados ni se alteraron las pruebas para hacerlas pasar.

## Encargo recibido

Texto exacto del encargo al agente de revisión:

> Trabaja en C:/Users/DAVID CADENA/Desktop/seminario/mesa-ayuda. Implementa pruebas pytest de integración y seguridad (tests/conftest.py, test_api.py, test_web.py, test_security.py etc; eres dueño solo tests/ nuevos, no modificar test_contrato.py ya histórico). Usa ../.venv/Scripts/python.exe. Lee app.py db.py service.py __main__.py. Debes cubrir roles, creación, filtros/paginación, CSRF login y API, SQLi, XSS, flujo asignación-en progreso-resolución-cierre, conflictos versión, errores, hashes, rate limit, health. Ejecuta y reporta bugs reales y sus tests, sin modificar implementación ni hacer commits. Pruebas meaningful no mirrors. Lee guías tmp/analisis de semanas 5/6 si necesario. No inventar evidencia ni intencionalmente introducir bugs. Envía findings pronto. Puedes corregir tests tuyos si estaban mal explicándolo. Yo manejaré implementación/commits y reporte final seguridad.

La instrucción de seguimiento delimitó la entrega a cuatro hallazgos reales con
líneas del commit revisado, sospechas verificadas y revisión de inyección, secretos,
contraseñas, roles y dependencias. El agente de revisión solo creó pruebas y este
informe; el agente principal aplicó las correcciones en una rama separada.

## Hallazgos confirmados

Las líneas de esta tabla corresponden a `a351f9c`, antes de las correcciones.
Severidad media significa que una entrada inválida produce un fallo de la petición;
estas reproducciones no demostraron acceso a datos ajenos ni omisión de permisos.

| Id | Ubicación inicial | Problema reproducido | Severidad y tipo | Evidencia | Corrección requerida |
| --- | --- | --- | --- | --- | --- |
| H-01 | `mesa_ayuda/service.py:37`, `:39` y `:45` | Una página entera arbitrariamente grande supera el rango de INTEGER de SQLite al calcular el desplazamiento y produce HTTP 500. | Media, validación de entrada y disponibilidad de la petición. | `test_pagina_fuera_de_rango_sqlite_se_rechaza`: `GET /api/tickets?page=999999999999999999999999999999` devolvió 500 en vez de 400; traceback `OverflowError`. | Limitar el rango de paginación antes de ejecutar la consulta y devolver 400. |
| H-02 | `mesa_ayuda/app.py:76` | `compare_digest` sobre cadenas no ASCII lanza `TypeError`; un token CSRF con `ñ` produce 500. | Media, validación de entrada. No se omitió el control CSRF. | `test_csrf_no_ascii_se_rechaza_con_error_controlado`: `POST /api/tickets` con `X-CSRF-Token: ñ` devolvió 500. | Rechazar el formato no admitido antes de comparar o comparar bytes de forma segura; mantener 400 para token inválido. |
| H-03 | `mesa_ayuda/app.py:193` | La asignación desde el formulario convierte un valor ausente mediante `int(None)` y produce 500. | Media, manejo de entrada incompleta. | `test_formulario_asignacion_sin_valor_devuelve_400`: POST autenticado con `accion=asignacion`, `version=1` y sin `valor`; traceback `TypeError`. | Validar la presencia del identificador y responder 400 sin modificar ticket ni historial. |
| H-04 | `mesa_ayuda/app.py:112` y `mesa_ayuda/templates/base.html:5` | Flask rechaza un Host no confiable antes de crear el adaptador de URL. La plantilla de error llama a `url_for` y falla con `AttributeError`. | Media, manejo de error en el control de Host. El Host no llegó a autorizarse. | `test_host_no_confiable_rechazado`: `GET /health`, `Host: atacante.invalid`; excepción al construir URL estática en la plantilla. | Devolver una respuesta autónoma que no dependa del adaptador cuando se rechaza el Host. |

## Sospechas verificadas

Estas comprobaciones separan defectos demostrados de inferencias de una lectura
rápida. No se presentan como vulnerabilidades corregidas.

| Hipótesis revisada | Clasificación | Verificación |
| --- | --- | --- |
| El diccionario de sentencias de `update_ticket` permite inyectar el nombre de una columna. | Falso positivo para el código revisado. | `column` se elige entre tres constantes internas. Ningún fragmento de la petición se concatena con SQL; los valores se pasan como parámetros. Una acción desconocida devuelve 400. |
| Un solicitante puede ascender a coordinador enviando `role` en JSON. | Falso positivo para los endpoints probados. | `g.user` se carga desde SQLite con el ID de la sesión firmada. El cuerpo de la petición no cambia ese rol. Las pruebas de abuso reciben 403 y conservan la versión del ticket. |
| La clave fija de las pruebas es una credencial real de producción. | Falso positivo para la fixture. | `test-only-key` existe únicamente en la configuración de prueba. La aplicación obtiene su clave del entorno o genera una clave local fuera del repositorio. Las contraseñas de las fixtures se generan al ejecutar la suite. |
| Un valor de contraseña se guarda directamente en `users.password_hash`. | Falso positivo para `create_user`. | Se usa `generate_password_hash(..., method="scrypt")`; las pruebas comprueban prefijo scrypt, sales distintas y verificación del hash, sin almacenar la contraseña original. |

## Lista de revisión

| Punto | Resultado de esta revisión |
| --- | --- |
| Inyección SQL | Consultas de autenticación, filtros, detalle, actualizaciones e historial parametrizadas. Las entradas `' OR 1=1 --` no autentican ni amplían la búsqueda. |
| Secretos en código e historial | No se observaron credenciales reales en los archivos revisados. Un barrido local de patrones de tokens GitHub y claves privadas, sobre 30 blobs únicos de las 8 revisiones que existían al ejecutarlo, devolvió cero coincidencias. Es un control limitado por patrones, no una garantía universal. `.env`, `instance/session.key` y la BD están ignorados por Git. |
| Contraseñas | scrypt con sal; longitud de 12 a 128 caracteres; no se exponen hashes en `/api/session`. |
| Control de acceso | Los solicitantes solo listan y consultan sus propios tickets. Solo el coordinador asigna y prioriza. Solo el técnico asignado o el coordinador inicia/resuelve; solo el coordinador cierra. Se probaron identificadores ajenos y roles enviados en el cuerpo. |
| Integridad | La versión optimista devuelve 409 ante actualización obsoleta y no añade un evento falso. Los tickets cerrados rechazan modificaciones; la resolución exige texto y estado previo válido. |
| CSRF y XSS | CSRF está presente en login y mutaciones; faltantes devuelven 400. Las vistas escapan `<script>` en asunto y descripción. H-02 documenta el fallo de formato que se detectó en el token. |
| Sesión y cabeceras | Cookie HttpOnly y SameSite Lax; CSP restringe scripts y marcos; `no-store` y `nosniff`. El modo HTTPS permite cookie Secure. |
| Dependencias | En el estado inicial `Flask` y `waitress` estaban declaradas sin versiones exactas. La fijación de versiones y el resultado de `pip-audit` se deben comprobar en los archivos finales y en el pipeline; este informe no afirma un resultado de auditoría que aún no había ejecutado este agente. |

## Alcance y limitaciones

La revisión es automatizada y se ejecutó contra una base SQLite temporal con cuentas
y tickets sintéticos. No sustituye una prueba de penetración ni demuestra que la
aplicación soporte tráfico público o múltiples instancias. El limitador de login es
local a la base y agrupa intentos por origen; una instalación detrás de un proxy o
con varios usuarios bajo una misma dirección necesita revisar su política y la
obtención confiable del origen. No se ha probado una infraestructura remota con TLS.

El primer examen por lectura identificó el desbordamiento de paginación y el token
no ASCII. La ejecución de los escenarios de formularios y Host rechazado hizo visibles
H-03 y H-04; por eso la evidencia de pruebas es necesaria además de leer el código.
No se atribuye a una revisión humana del estudiante un hallazgo que hizo este agente.

Quedan fuera de este informe la entrevista con cliente, la validación de requisitos
de negocio y la sustentación. El resultado final, las dependencias fijadas y la
auditoría deben consultarse en el informe de seguridad y las evidencias finales.
