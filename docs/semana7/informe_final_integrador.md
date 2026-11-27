# Informe final de la mesa de ayuda

David Juliam Cadena Barrera

26 de noviembre de 2026

Repositorio: https://github.com/C4DEN4/mesa-ayuda-seminario

## 1 Problema y alcance del proyecto

La mesa de ayuda convierte reportes de soporte dispersos en incidentes con identificador, prioridad, responsable y estado. El punto de partida es la propuesta de la semana 2: pequeñas organizaciones reciben solicitudes por mensajes o conversaciones informales y pierden seguimiento. Un caso representativo es un equipo que no permite iniciar sesión y cuyo reporte llega sin contexto suficiente para atenderlo.

La solución construida es un prototipo web local. Un solicitante registra asunto y descripción; el coordinador revisa la prioridad y asigna un técnico; el técnico documenta la solución y el coordinador cierra el caso. El historial muestra quién realizó cada acción y cuándo. Este flujo permite comprobar el recorrido de un ticket sin depender de servicios externos ni de una API de IA en ejecución.

### Usuarios y alcance funcional

| Rol | Responsabilidad en el prototipo |
| --- | --- |
| Solicitante | Crear y consultar sus incidentes. No asigna ni cambia la prioridad después del registro. |
| Técnico | Consultar la bandeja de soporte y trabajar en los tickets que le fueron asignados. |
| Coordinador | Priorizar, asignar, supervisar y cerrar incidentes resueltos. |

La implementación incluye autenticación, validación de campos, filtros y paginación, consulta de detalle, cambios de estado y registro de eventos. No incluye correo, adjuntos, facturación, clasificación automática con IA ni compromisos de nivel de servicio. Estos elementos no se incorporaron porque la propuesta de origen no los solicita.

### Fuente y validación pendiente

La propuesta aportada define el problema y el objetivo; no es una transcripción de entrevista. Las necesidades derivadas y los supuestos del prototipo deben ser validados por un cliente o por un compañero que represente ese papel durante al menos quince minutos. No se afirma que esa entrevista, su consentimiento o la aceptación del cliente ya hayan ocurrido.

Evidencia: [propuesta del proyecto](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/docs/propuesta.md) y [documento de requisitos y bitácora de semana 3](https://github.com/C4DEN4/mesa-ayuda-seminario/tree/main/docs/semana3). El alcance verificable también se describe en [README](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/README.md).

## 2 Arquitectura y solución implementada

El prototipo utiliza Python con Flask para las rutas web y la API, SQLite para los datos y Waitress como servidor WSGI local. Se elige un monolito por capas para mantener una sola unidad de instalación y una base de datos sin servicio independiente. La decisión favorece mantenimiento y demostración en un equipo; limita el crecimiento a múltiples instancias y requiere revisar la persistencia si aumenta la concurrencia.

| Capa o archivo | Responsabilidad y evidencia |
| --- | --- |
| app.py | Sesión, CSRF, encabezados de seguridad, rutas HTML y JSON; delega las reglas al servicio. |
| service.py | Permisos, visibilidad de tickets, asignación, estados, historial y conflictos de versión. |
| domain.py | Contrato puro de validación de asunto, descripción y prioridad. |
| db.py | Esquema, conexión SQLite, claves foráneas y creación de cuentas con scrypt. |
| templates y static | Interfaz HTML con contenido escapado y estilos locales. |

### Datos y coherencia de las operaciones

La tabla users conserva alias, rol y hash de contraseña. tickets guarda los campos del incidente, solicitante, técnico asignado, resolución, fechas y versión. events relaciona cada acción con su ticket y actor. Los intentos de inicio de sesión se conservan brevemente para limitar su frecuencia. Las consultas reciben parámetros; los valores de usuario no forman la sintaxis SQL.

Crear un ticket y su primer evento ocurre dentro de una misma transacción. Las actualizaciones incluyen id y versión en la condición del UPDATE; una versión obsoleta produce 409. El historial se inserta solo cuando la actualización fue aceptada. Esta estrategia evita sobrescribir silenciosamente la modificación de otro usuario.

### Ciclo de vida controlado

El flujo es abierto, en_progreso, resuelto y cerrado. Antes de iniciar debe existir un técnico asignado; para resolver se exige una descripción de la solución. El cierre corresponde al coordinador y bloquea cambios posteriores. Las reglas viven en el servidor, por lo que ocultar un botón no es el único mecanismo de autorización.

Evidencia: [mesa_ayuda/service.py](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/mesa_ayuda/service.py), [mesa_ayuda/db.py](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/mesa_ayuda/db.py) y [ADR, matriz de alternativas, modelo y diagramas de semana 4](https://github.com/C4DEN4/mesa-ayuda-seminario/tree/main/docs/semana4).

## 3 Uso de IA en las fases del ciclo de vida

El asistente de código se utiliza como apoyo para transformar la propuesta en artefactos, implementar reglas y proponer verificaciones. La aplicación entregada no consulta un modelo para atender tickets. La revisión técnica se apoya en código, pruebas ejecutables y registros; no se presenta como revisión humana del estudiante una actividad efectuada por el agente.

| Fase | Apoyo del agente | Verificación y evidencia |
| --- | --- | --- |
| Requisitos | Organización de necesidades, historias, criterios y preguntas de validación. | Se contrasta con la propuesta S2; los supuestos se identifican. docs/semana3. |
| Diseño | Comparación de alternativas, ADR, modelo, API y diagramas. | Coherencia con el alcance y con el código; matriz ponderada. docs/semana4. |
| Construcción | Validación HU-01, servicio de tickets, autenticación e interfaz. | Contrato, lectura de cambios y ejecuciones rojo/verde/refactor. domain.py y service.py. |
| Pruebas | Casos normales, límites, errores y abuso de permisos. | Ejecución pytest y evidencias; no modificar expectativas para ocultar errores. tests/. |
| Despliegue | Guía reproducible y configuración del servidor local. | Instalación limpia y comprobación /health; no equivale a hosting público. docs/despliegue.md. |
| Mantenimiento | Lista de seguridad, dependencias, recuperación y operación. | Linter, auditoría y riesgos documentados. revision_seguridad.md y docs/operacion.md. |

### Trazabilidad del trabajo

La bitácora raíz registra decisiones aceptadas, ajustadas o rechazadas, su razón y la verificación. Los registros de requisitos y diseño complementan ese documento. Los commits iniciales muestran que las pruebas precedieron al módulo: [ac5d55c](https://github.com/C4DEN4/mesa-ayuda-seminario/commit/ac5d55c) contiene el contrato y las pruebas; [f34c0ea](https://github.com/C4DEN4/mesa-ayuda-seminario/commit/f34c0ea) incorpora la implementación y catorce casos aprobados; [1f71b6c](https://github.com/C4DEN4/mesa-ayuda-seminario/commit/1f71b6c) extrae validación común y constantes conservando las pruebas.

Una respuesta generada no demuestra que el requisito sea del cliente, que el sistema sea seguro ni que el despliegue funcione. La utilidad de la IA se evalúa por artefactos inspeccionables y ejecuciones concretas. La responsabilidad de aprobar el alcance y de comprenderlo para la sustentación sigue siendo del estudiante.

Evidencia: [bitacora_ia.md](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/bitacora_ia.md), [docs/plan_pruebas.md](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/docs/plan_pruebas.md) y [historial de cambios](https://github.com/C4DEN4/mesa-ayuda-seminario/commits/main).

## 4 Casos de verificación y límites de la evidencia

Esta sección distingue errores observados de decisiones preventivas y de información ausente. No atribuye al asistente fallos que no fueron registrados. La rúbrica solicita tres errores concretos de IA en fases distintas; la documentación disponible no autoriza inventarlos. Los casos siguientes muestran qué pudo comprobarse y dónde queda una limitación académica.

### Caso 1 Requisitos sin entrevista de cliente

La propuesta de semana 2 permite definir un prototipo, pero no contiene las citas de una entrevista exigidas en semana 3. Al revisar la fuente se detectó que convertir sus frases en una conversación real daría una falsa evidencia. La corrección consiste en citar la propuesta como propuesta, identificar necesidades derivadas y dejar preguntas para validación. No se inventan un entrevistado, una fecha de entrevista ni una autorización de uso de transcripción.

Verificación: comparación con la fuente y con la guía académica. Evidencia: [requisitos, preguntas y bitácora de semana 3](https://github.com/C4DEN4/mesa-ayuda-seminario/tree/main/docs/semana3), commit [48b542c](https://github.com/C4DEN4/mesa-ayuda-seminario/commit/48b542c). Es una carencia de evidencia, no un fallo de software ni una entrevista completada.

### Caso 2 Error aritmético en la matriz de diseño

El borrador de diseño generado por el agente indicó un total de 50 para la alternativa C. Al recalcular la suma de peso por puntaje con un assert, la verificación obtuvo los totales 85, 82 y 51; la discrepancia hizo fallar el control. Se corrigió el total de C a 51 sin modificar pesos ni puntajes para acomodar la conclusión. La alternativa elegida no cambió, pero se eliminó una cifra incorrecta antes de presentar la matriz.

Evidencia: [matriz y ADR de semana 4](https://github.com/C4DEN4/mesa-ayuda-seminario/tree/main/docs/semana4) y [docs/semana4/verificacion_matriz.json](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/docs/semana4/verificacion_matriz.json), [fallo reproducido](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/docs/semana4/matriz_borrador_reproducido.txt) y [verificación corregida](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/docs/semana4/matriz_corregida_verificada.txt). El registro conserva los valores recalculados; el commit [48b542c](https://github.com/C4DEN4/mesa-ayuda-seminario/commit/48b542c) incluye estos artefactos.

### Caso 3 Construcción con pruebas antes del código

El primer registro de pytest falló porque no existía el paquete mesa_ayuda. Esto demuestra que el conjunto de pruebas se ejecutó antes de implementar el contrato. El rojo es un error de colección por importación, no una función que produjo un resultado incorrecto. Después de crear validar_incidente pasaron catorce casos; tras extraer _texto y las constantes, se mantuvieron los mismos catorce resultados.

Evidencia: [rojo](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/docs/evidencias/01_rojo.txt), [verde](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/docs/evidencias/02_verde.txt), [refactor](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/docs/evidencias/03_refactor.txt); commits [ac5d55c](https://github.com/C4DEN4/mesa-ayuda-seminario/commit/ac5d55c), [f34c0ea](https://github.com/C4DEN4/mesa-ayuda-seminario/commit/f34c0ea) y [1f71b6c](https://github.com/C4DEN4/mesa-ayuda-seminario/commit/1f71b6c).

### Hallazgo adicional del incremento

La suite inicial de integración registró 60 aprobadas y cuatro fallidas en a351f9c. Los fallos reales eran entradas extremas o incompletas que producían 500: paginación fuera del rango SQLite, token CSRF no ASCII, asignación sin identificador y Host rechazado cuya plantilla intentaba resolver URLs. Las correcciones quedaron separadas en 1a66122, a5221cd, 1cdf39d y c67e238. Después pasaron las mismas 64 pruebas. Evidencia: docs/revision_ia.md y docs/evidencias/04_revision_inicial.txt.

## 5 Resultados de pruebas y revisión de calidad

El contrato HU-01 utiliza pruebas normales, casos de frontera inclusivos y entradas inválidas. Sus ejemplos comprueban tanto el valor normalizado como la excepción. El refactor inicial no cambia ese archivo de pruebas: extrae una función común para el texto y un catálogo de prioridades. Las evidencias registradas permiten comparar el resultado antes y después.

### Estado verificable de las ejecuciones

La suite ampliada terminó con 64 pruebas aprobadas en 25,63 segundos en Windows y Python 3.13.2. La cobertura total fue del 82 %: dominio y persistencia 100 %, servicio 98 % y aplicación 90 %. La CLI interactiva no está cubierta por esta medición (0 %). Evidencia: docs/evidencias/05_pruebas_finales.txt. Una instalación en carpeta y entorno nuevos volvió a instalar las dependencias, inicializó el esquema y ejecutó las mismas 64 pruebas con éxito en 23,46 segundos. Registro: docs/evidencias/09_instalacion_limpia.txt.

Ruff 0.17.6 ejecutó las reglas E, F, B y S sin avisos en el estado revisado. Las excepciones de pruebas se explican en la configuración y el informe de seguridad. Evidencia: docs/evidencias/06_linter.txt.

pip-audit 2.10.1 auditó las ocho dependencias de ejecución fijadas sin vulnerabilidades conocidas en esa consulta. Esto depende de la base de avisos y de la fecha de consulta. Evidencia: docs/evidencias/07_auditoria_dependencias.json. La auditoría adicional de desarrollo revisó 41 dependencias sin avisos conocidos; su resultado queda en docs/evidencias/08_auditoria_desarrollo.json.

La ejecución 45937464740 de GitHub Actions terminó con resultado success para el commit 18789e9. Su matriz verificó Python 3.11 y 3.13 con instalación, linter, pruebas y auditoría de dependencias de ejecución. El enlace conserva esta ejecución confirmada; posteriores cambios de documentación pueden activar otras ejecuciones.

### Comprobaciones funcionales y de operación

Para RNF-02 se cargaron 1000 tickets y se midieron treinta consultas secuenciales de la primera página por Flask test_client: 25 resultados en cada respuesta, mediana de 1,307 ms y máximo de 2,589 ms, por debajo del objetivo de 2 s. Incluye WSGI, SQL y serialización, sin red, navegador ni concurrencia. El registro conserva todas las muestras en docs/evidencias/11_operacion.json.

Los controles presentes en el código incluyen scrypt para contraseñas, sesión firmada, cookie HttpOnly y SameSite, expiración configurada, límites de cuerpo, validación de hosts, consultas parametrizadas y encabezados de seguridad. La existencia de estos controles se observa en el código; su cobertura efectiva se comprueba con los archivos de pruebas y con el informe de revisión.

### Alcance de la conclusión

Los resultados respaldan los casos y el entorno medidos; no prueban ausencia total de vulnerabilidades ni aceptación del cliente. La medición local de primera página no representa tráfico concurrente ni latencia de red. Quedan pendientes una revisión completa de accesibilidad y la recuperación del equipo de operación, con su clave de sesión y sus permisos.

Evidencia: [tests/test_contrato.py](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/tests/test_contrato.py), [docs/plan_pruebas.md](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/docs/plan_pruebas.md), [revision_seguridad.md](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/revision_seguridad.md), [medición y recuperación](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/docs/evidencias/11_operacion.json) y [ejecución de GitHub Actions](https://github.com/C4DEN4/mesa-ayuda-seminario/actions/runs/45937464740). Commit de referencia: [18789e98bd0573df29ba5513182c418b92b8201b](https://github.com/C4DEN4/mesa-ayuda-seminario/commit/18789e98bd0573df29ba5513182c418b92b8201b).

## 6 Decisiones éticas legales y de responsabilidad

La demostración utiliza alias y tickets sintéticos. Se evita recolectar documentos de identidad, teléfonos, números de tarjeta o datos de salud. Los campos de texto libre pueden recibir información personal si un usuario la escribe; por eso el prototipo debe advertir que no se incluyan secretos ni datos de terceros y no se debe conectar a un proceso real sin una política aprobada.

### Protección de datos aplicada

La Ley 1581 de 2012 vincula el tratamiento de datos con una finalidad informada y, salvo las excepciones legales, con autorización previa e informada. Para este proyecto, una futura operación real requiere identificar responsable, finalidad, canal de atención de derechos y reglas de conservación. El prototipo no implementa por sí solo todos esos procesos ni se presenta como certificación de cumplimiento. Fuente: [Ley 1581 de 2012 en el normograma de Cancillería](https://cancilleria.gov.co/normograma/compilacion/docs/ley_1581_2012.htm).

### Prioridad sin discriminación automática

No se pide a un modelo que asigne urgencia a partir de estilo de escritura, nombre o cargo del solicitante. La prioridad la selecciona una persona y el coordinador puede revisarla. Esto evita automatizar una clasificación de impacto no validada; aun así, la organización debe acordar criterios observables para alta y crítica, revisar decisiones y permitir correcciones.

### Transparencia y autoría

La asistencia de IA en el diseño, código, pruebas y documentos se declara en la bitácora. La sustentación debe explicar las decisiones y sus límites. No se atribuyen al estudiante entrevistas, pruebas manuales ni opiniones que no haya realizado. Antes de entregar, el estudiante revisa el contenido, verifica que pueda explicar cada parte y conserva la trazabilidad de los cambios.

La propiedad intelectual se gestiona conservando la licencia elegida para el proyecto y las licencias de sus dependencias. El uso de un asistente no sustituye la revisión de licencias ni autoriza reutilizar material confidencial. El repositorio contiene código del prototipo y datos de demostración, sin copiar conversaciones privadas de clientes.

### Dilema concreto

Completar la tabla de necesidades con citas inventadas haría parecer terminada la semana 3, pero ocultaría la ausencia de validación y podría introducir requisitos falsos. Se elige mantener esa ausencia visible y preparar preguntas para una entrevista auténtica. La calidad de la evidencia prevalece sobre una apariencia de entrega completa.

## 7 Despliegue operación y mantenimiento

El código se instala en un entorno virtual y se sirve con Waitress en 127.0.0.1. La base y la clave de sesión local se conservan en instance/, excluida de Git. Los comandos de inicialización no borran el esquema existente; las cuentas se crean por CLI y las contraseñas se solicitan de forma oculta. La demo se limita a una base vacía para evitar sobrescribir datos.

### Instalación reproducible

La guía incluye clonación, instalación de versiones fijadas, pruebas, linter, auditoría, inicialización y arranque. El endpoint /health comprueba que la base pueda consultarse. Una respuesta local de salud no acredita disponibilidad externa; la publicación en GitHub distribuye código y documentación, no un servicio con dominio público.

### Configuración y secretos

MESA_SECRET_KEY permite aportar la clave de firma desde el entorno. Si falta, el prototipo genera una clave local persistente fuera del repositorio. MESA_HTTPS controla el atributo Secure de la cookie y debe corresponder al transporte usado. Un despliegue de red futuro requiere dominio, TLS, hosts confiables y configuración del proxy; estos elementos no se simulan con una URL del repositorio.

### Operación y reversión

El plan propone revisar salud, atender incidentes sin asignación y respaldar cuando cambien datos. Se ensayó sqlite3.backup y restauración en archivos temporales: los 1000 tickets y 1000 eventos coincidieron, integrity_check devolvió ok y se recuperaron primera página e historial de muestra. Copiar, reabrir y verificar tardó 0,155 s; no es un RTO de producción ni incluye la recuperación del equipo o de session.key. Los objetivos operativos de una jornada de pérdida máxima y una hora de recuperación siguen sujetos a un ensayo del entorno real.

Para actualizar se conserva el commit anterior y una copia compatible de datos, se instalan las dependencias nuevas y se ejecutan verificaciones. Si el cambio falla, se revierte al checkout anterior y se restaura la copia antes de reabrir el servicio. Un cambio de esquema exige un plan de migración y un ensayo; el proyecto no ofrece migraciones automáticas de todas las versiones.

Evidencia: [docs/despliegue.md](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/docs/despliegue.md), [docs/operacion.md](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/docs/operacion.md), [script de verificación operativa](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/scripts/verificar_operacion.py), [mesa_ayuda/__main__.py](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/mesa_ayuda/__main__.py) y [documentación oficial de seguridad de Flask](https://flask.palletsprojects.com/en/stable/web-security/).

## 8 Conclusiones y siguientes pasos

El resultado es un prototipo mantenible con un flujo de incidentes que puede inspeccionarse desde la interfaz, la API, las pruebas y el historial de cambios. La estructura separa contrato, reglas, persistencia y presentación; así, una mejora futura puede verificarse sin depender del asistente que ayudó a escribirla. La bitácora conserva las decisiones y sus motivos para que el estudiante pueda revisarlas y asumirlas.

### Aprendizajes técnicos que se pueden demostrar

El ciclo pruebas primero deja un rastro concreto: contrato y pruebas antes del módulo, catorce casos aprobados tras implementar y el mismo resultado después del refactor. La sesión autenticada no reemplaza la autorización de cada operación; la API y la web deben usar las mismas reglas. La versión de un ticket evita pérdida de actualizaciones y la transacción conserva coherencia entre datos e historial.

### Pendientes que requieren participación humana

| Pendiente | Acción necesaria |
| --- | --- |
| Entrevista y permiso | Realizar al menos quince minutos con cliente o compañero y autorizar el uso de la transcripción con IA. |
| Validación del alcance | Confirmar roles, prioridad, reglas de cierre y requisitos no funcionales; reemplazar supuestos por evidencia. |
| Plantilla final | Comparar estas ocho secciones con informe_final_integrador.md, no incluido en los archivos recibidos. |
| Sustentación | Ensayar diez minutos, explicar el código y preparar cuatro minutos de preguntas. |
| Evaluaciones | Completar autoevaluación y coevaluación cuando el docente publique sus formatos. |

La rúbrica de la entrega final pide tres errores concretos de IA en fases distintas y sus commits. Se documentan un error aritmético de diseño y cuatro defectos de construcción. La ausencia de entrevista es una limitación de requisitos, no una respuesta errónea del cliente. No se considera cumplido el requisito de tres fases solo por redactar tres apartados; debe complementarse únicamente con evidencia auténtica.

El siguiente incremento debe partir de la entrevista validada y de los resultados de operación. Solo después se evalúan nuevas funciones como adjuntos, avisos o compromisos de servicio. Antes de una operación pública se acuerdan alojamiento, protección de datos, copias probadas y responsabilidades.

Repositorio y evidencias: [C4DEN4/mesa-ayuda-seminario](https://github.com/C4DEN4/mesa-ayuda-seminario). Guion de preparación: [docs/sustentacion.md](https://github.com/C4DEN4/mesa-ayuda-seminario/blob/main/docs/sustentacion.md).

## Referencias y enlaces de evidencia

- Repositorio y rutas de código: https://github.com/C4DEN4/mesa-ayuda-seminario
- Propuesta y requisitos: https://github.com/C4DEN4/mesa-ayuda-seminario/tree/main/docs/semana3
- Diseño y ADR: https://github.com/C4DEN4/mesa-ayuda-seminario/tree/main/docs/semana4
- Historial rojo: https://github.com/C4DEN4/mesa-ayuda-seminario/commit/ac5d55c
- Historial verde: https://github.com/C4DEN4/mesa-ayuda-seminario/commit/f34c0ea
- Refactor: https://github.com/C4DEN4/mesa-ayuda-seminario/commit/1f71b6c
- Ley 1581 de 2012: https://cancilleria.gov.co/normograma/compilacion/docs/ley_1581_2012.htm
- Seguridad de Flask: https://flask.palletsprojects.com/en/stable/web-security/
