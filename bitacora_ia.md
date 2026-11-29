# Bitácora de uso de IA

Proyecto: Mesa de ayuda para gestionar incidentes técnicos  
Estudiante: David Juliam Cadena Barrera  
Asistente: OpenAI Codex, modo agente de código, con revisión delegada de pruebas y documentos  
Fecha de trabajo: 2026-11-26, zona America/Bogota

Este registro describe decisiones ejecutadas por el agente durante la elaboración del proyecto.
No atribuye al estudiante una entrevista, revisión de código o ensayo que no haya realizado.
Las fechas de las guías son fechas de entrega; los commits conservan la fecha real del trabajo.
Las entradas identificadas como instrucciones de trabajo son encargos al agente, no respuestas
de una conversación anterior que no está disponible.

## Semana 5 Construcción y pruebas

### Entrada 1 Pruebas antes de implementar

- **Funcionalidad:** HU-01 registrar incidente.
- **Fecha:** 2026-11-26.
- **Prompt o sugerencia:** Instrucción de trabajo: «Escribir el contrato de validar_incidente
  y pruebas para dos casos normales, límites inclusivos y datos inválidos antes del código».
- **Decisión:** Aceptada.
- **Por qué:** la guía exige evidencia temporal real y casos que se puedan ejecutar.
- **Verificación:** pytest falla por módulo ausente en [01_rojo.txt](docs/evidencias/01_rojo.txt).
- **Commit relacionado:** `ac5d55c` (pruebas); log conservado en `f34c0ea`.

### Entrada 2 Validación sin dependencias adicionales

- **Fecha:** 2026-11-26.
- **Prompt o sugerencia:** Implementar `validar_incidente(asunto, descripcion, prioridad)`
  con recorte de espacios, rangos inclusivos y ValueError.
- **Decisión:** Aceptada.
- **Por qué:** es una función de dominio comprobable sin base de datos ni servidor web.
- **Verificación:** 14 pruebas aprobadas en [02_verde.txt](docs/evidencias/02_verde.txt).
- **Commit relacionado:** `f34c0ea`.

### Entrada 3 Límites verificables

- **Fecha:** 2026-11-26.
- **Prompt o sugerencia:** Convertir la solicitud general de registro de incidentes en un
  contrato con asunto 3–120, descripción 10–2000 y cuatro prioridades.
- **Decisión:** Aceptada con cambios.
- **Por qué:** esos límites permiten probar el prototipo, pero la propuesta no los fija.
  Se documentan como decisiones del prototipo por validar, sin atribuirlos al cliente.
- **Verificación:** comparación con la propuesta S2 y pruebas de límites mínimo/máximo,
  exceso de un carácter, espacios y tipos no textuales.
- **Commit relacionado:** `ac5d55c`, contrato README.

### Entrada 4 Función ajena al dominio

- **Fecha:** 2026-11-26.
- **Prompt o sugerencia:** Alternativa evaluada por el agente: reutilizar `calcular_total`
  del banco de prompts S2 como funcionalidad del proyecto.
- **Decisión:** Rechazada.
- **Por qué:** es un ejercicio de tienda y no resuelve el registro de incidentes de la propuesta
  Actividad 2. Se seleccionó la historia HU-01 de la mesa de ayuda.
- **Verificación:** contraste del banco de prompts con la propuesta; el código final no
  contiene operaciones de ventas ni cálculo de descuentos.
- **Commit relacionado:** `ac5d55c`, elección del contrato HU-01.

### Entrada 5 Refactor sin cambiar pruebas

- **Fecha:** 2026-11-26.
- **Prompt o sugerencia:** Extraer validación de texto a `_texto` y prioridades a una constante.
- **Decisión:** Aceptada.
- **Por qué:** elimina repetición manteniendo el contrato observable.
- **Verificación:** las mismas 14 pruebas permanecen idénticas y pasan en
  [03_refactor.txt](docs/evidencias/03_refactor.txt); comprobar `git diff f34c0ea 1f71b6c -- tests`.
- **Commit relacionado:** `1f71b6c`.

## Semana 6 Revisión y correcciones

### Entrada 6 Segunda revisión de IA

- **Fecha:** 2026-11-26.
- **Prompt o sugerencia:** «Implementa pruebas pytest de integración y seguridad. Cubre
  roles, creación, filtros/paginación, CSRF login y API, SQLi, XSS, flujo asignación-en
  progreso-resolución-cierre, conflictos de versión, errores, hashes, rate limit y health.
  Ejecuta y reporta bugs reales y sus tests, sin modificar implementación».
- **Decisión:** Aceptada.
- **Por qué:** separar propuesta de corrección y verificación evita aceptar hallazgos sin prueba.
- **Verificación:** suite inicial 60 aprobadas / 4 fallidas. Tabla con líneas del código revisado,
  sospechas descartadas y evidencia en [revisión IA](docs/revision_ia.md).
- **Commit relacionado:** `a351f9c`; log [04_revision_inicial.txt](docs/evidencias/04_revision_inicial.txt).

### Entrada 7 Manejo de entradas hostiles

- **Fecha:** 2026-11-26.
- **Prompt o sugerencia:** Rechazar páginas fuera del rango SQLite, comparar CSRF como bytes,
  validar técnico ausente y responder Host no confiable sin renderizar una plantilla dependiente
  del enrutamiento rechazado.
- **Decisión:** Aceptada con cambios.
- **Por qué:** se reprodujo cada fallo y se limitó la corrección a su causa. El host inválido
  necesita una respuesta de texto independiente de `url_for`, no solo otra plantilla.
- **Verificación:** cada una de las cuatro regresiones pasó por separado; suite completa 64/64.
- **Commit relacionado:** `1a66122`, `a5221cd`, `1cdf39d`, `c67e238`.

### Entrada 8 Trabajo del agente en rama delimitada

- **Fecha:** 2026-11-26.
- **Prompt o sugerencia:** Corregir únicamente los cuatro hallazgos confirmados en
  `fix/revision-seguridad`, conservar pruebas y revisar el diff antes de integrar.
- **Decisión:** Aceptada.
- **Por qué:** permite inspeccionar los cambios y relacionar cada corrección con su prueba.
- **Verificación:** diff revisado, cuatro commits separados, formato Ruff y merge no fast-forward.
- **Commit relacionado:** `1a66122` a `78a8eda`; merge visible en `git log --graph --oneline`.

### Entrada 9 Falsas alarmas de SQL

- **Fecha:** 2026-11-26.
- **Prompt o sugerencia:** Sospecha revisada: elegir una sentencia SQL mediante `statements[column]`
  podría permitir que el usuario elija columnas arbitrarias.
- **Decisión:** Rechazada.
- **Por qué:** las tres claves se seleccionan por ramas con constantes internas; el valor del usuario
  se pasa por parámetros. No se concatena texto del usuario en la consulta.
- **Verificación:** lectura del servicio y pruebas de búsqueda con payload SQL; ver revisión IA.
- **Commit relacionado:** `a351f9c` (código revisado; no necesitó corrección por esta sospecha).

### Entrada 10 Dependencias y documentación ejecutable

- **Fecha:** 2026-11-26.
- **Prompt o sugerencia:** Fijar dependencias, auditar ejecución/desarrollo y verificar instalación,
  inicialización y pruebas en una copia limpia.
- **Decisión:** Aceptada.
- **Por qué:** los comandos del README deben ser reproducibles fuera del entorno de construcción.
- **Verificación:** evidencias 06 a 09 en `docs/evidencias/`; configuración CI en
  `.github/workflows/ci.yml`. El resultado del pipeline se comprueba en GitHub.
- **Commit relacionado:** `18789e9` (CI y revisión).

## Requisitos diseño y entrega final

### Entrada 11 Fuente documental y entrevista

- **Fecha:** 2026-11-26.
- **Prompt o sugerencia:** Continuar requisitos desde Actividad 2 de S2, sin fabricar entrevista
  ni consentimiento, y distinguir citas de la propuesta de supuestos nuevos.
- **Decisión:** Aceptada con cambios.
- **Por qué:** la propuesta define el problema, pero no sustituye la entrevista que pide S3.
- **Verificación:** guion preparado, matriz con fuente y preguntas pendientes en `docs/semana3/`.
- **Commit relacionado:** `48b542c` (requisitos y diseño).

### Entrada 12 Cálculo de arquitectura

- **Fecha:** 2026-11-26.
- **Prompt o sugerencia:** Comparar tres alternativas mediante una matriz ponderada y verificar
  los totales con código antes de cerrar el documento.
- **Decisión:** Aceptada con cambios.
- **Por qué:** el borrador de IA decía50 para C; el cálculo comprobó51. Se corrigió el total
  conservando pesos y puntajes, sin acomodarlos al ganador.
- **Verificación:** [script](docs/semana4/verificar_matriz.py) y
  [resultado](docs/semana4/verificacion_matriz.json); totales 85, 82, 51.
- **Commit relacionado:** `48b542c` (requisitos y diseño).

### Entrada 13 Entrega y sustentación

- **Fecha:** 2026-11-26.
- **Prompt o sugerencia:** Preparar informe, diapositivas y guion con evidencias reales y separar
  lo ejecutado de las validaciones humanas pendientes.
- **Decisión:** Aceptada.
- **Por qué:** una presentación no demuestra una entrevista ni una sustentación realizada.
- **Verificación:** PDFs y fuentes en `docs/semana7/`, control de entrega y guion de 10 minutos.
- **Commit relacionado:** commit documental de informe final y sustentación.

### Entrada 14 Aclaración del caso simulado de semana 3

- **Fecha:** 2026-11-27.
- **Prompt o sugerencia:** «Haz esos ajustes en el informe de la semana 3 y revisa
  que el Anexo A y la tabla de necesidades mantengan la misma aclaración. Actualiza
  también los documentos en el repositorio».
- **Decisión:** Aceptada con cambios.
- **Por qué:** la versión 1.2 editada por el estudiante añadía un caso simulado,
  mientras que la tabla aún presentaba citas de la propuesta. La versión 1.3
  distingue la fuente documental S2 y las citas simuladas, sin acreditar P-01.
- **Verificación:** siete fragmentos cotejados con sus respuestas A-01 a A-07,
  Word y Markdown sincronizados, PDF de nueve páginas inspeccionado y enlaces
  actualizados. El original 1.2 se conservó intacto.
- **Commit relacionado:** `docs: unificar aclaracion del caso simulado en semana 3`.

## Resumen de las entradas 1 a 14

| Decisión | Cantidad |
|---|---:|
| Aceptadas | 7 |
| Aceptadas con cambios | 5 |
| Rechazadas | 2 |

## Errores que atraparon las pruebas

Las primeras pruebas fallaron porque aún no existía el módulo, evidencia del orden de construcción.
Después, las pruebas de abuso encontraron cuatro errores reales del código generado: página enorme,
CSRF Unicode, técnico ausente y Host rechazado. Los tres primeros producían 500;
el rechazo de Host hacía fallar el manejo de la página de error.
No se cambiaron las expectativas para hacerlas pasar: se corrigió la implementación y se conservó
el fallo inicial. El cálculo automático detectó también el total incorrecto de la matriz de diseño.

## Reflexión final

La IA aceleró la conversión del problema en contratos, código y documentos consistentes.  
Los casos normales pasaron antes que las entradas hostiles y los límites del protocolo.  
Las pruebas de abuso evitaron entregar cuatro fallos que una lectura superficial podía omitir.  
El refactor conservó los contratos y las mismas pruebas de la primera funcionalidad.  
Verificar la matriz con un script evitó que un número incorrecto quedara en el diseño.  
El siguiente paso humano es contrastar los supuestos con una entrevista autorizada.  
La revisión del estudiante y su capacidad de explicar el código completan la evidencia académica.

## Semana 7 Suite formal de pruebas y registro

Actividad recibida: `Tarea_Semana_7.pdf`, distinta del informe integrador que antes se agrupó
en la carpeta semana 7. Fecha de ejecución: 2026-11-28 según los logs UTC; fecha de preparación
del entregable: 2026-11-29. Se conservan las fechas reales de los registros.
El trabajo siguiente fue realizado por agentes Codex, no se atribuye a una revisión manual del
estudiante ni a una validación de cliente. La evidencia está en `docs/semana7_pruebas/`.

### Entrada 15 Diseño de casos con técnicas formales

- **Prompt usado, resumen:** seleccionar tres funciones puras existentes; diseñar particiones
  válidas e inválidas, valores vecinos de cada límite y ocho combinaciones de validez de asunto,
  descripción y prioridad. Usar como oráculo las reglas entregadas de HU-01, HU-03, HU-05 y el
  contrato documentado; no consultar la implementación para decidir los esperados.
- **Resultado:** 69 casos: 47 para validar_incidente, 13 para _texto aplicado a resolución y 9
  para require_role. Incluyen 18 casos de valores límite y las ocho decisiones R1.
- **Decisión:** Aceptada con cambios.
- **Por qué:** las reglas son contratos provisionales del prototipo. Se identifican los límites
  numéricos que no aplican a roles y se mantiene P-01/P-02/P-03 pendiente; no se inventa acuerdo
  del cliente. _texto valida resolución, no estados; require_role no comprueba asignación.
- **Verificación:** catálogo de 69 IDs cotejado con funciones y colección pytest, tabla de casos
  en `registro_pruebas.md` y catálogo completo en `docs/semana7_pruebas/casos.json`.

### Entrada 16 Generación y revisión de pruebas de IA

- **Prompt usado, resumen:** a un agente se pidieron nueve pruebas iniciales, tres por función,
  con reglas explícitas e imports, sin leer producción ni tests existentes. En un encargo
  separado se exigió parametrize con comentario por fila, IDs estables, esperados fijos y
  pytest.raises del tipo exacto para implementar la suite formal.
- **Resultado:** borrador guardado sin alterar y revisión de sus nueve propuestas: cuatro
  conservadas, cuatro corregidas por cobertura/trazabilidad y una descartada por redundancia.
  No se encontró ni se fabricó un esperado falso para presentar una corrección inexistente.
- **Decisión:** Aceptada con cambios.
- **Por qué:** se separaron límites y catálogo, se completaron vecinos y tipos inválidos, y se
  evitó atribuir a los roles inventados usuarios reales del sistema. Las pruebas históricas
  permanecieron intactas. Los esperados no se ajustaron para coincidir con el código.
- **Verificación:** 133 casos aprobados en 34,81 s, cobertura 82 %, Ruff sin avisos. Ver
  `docs/semana7_pruebas/evidencias/04_suite_completa.txt`, `05_linter.txt`,
  `revision_propuestas.json` y `revision_casos.csv`. Son verificaciones automatizadas;
  no se presentan como aprobación académica del estudiante.

### Entrada 17 Datos sintéticos reutilizables

- **Prompt usado, resumen:** generar un fixture compartido con contexto local, tildes, ñ,
  apóstrofo y casos difíciles, sin personas reales; usar alias e identificadores inventados
  y longitudes deterministas. No añadir teléfonos o correos a funciones que no los reciben.
- **Resultado:** fixture `datos_sinteticos` en `tests/semana7/conftest.py`, utilizado en
  normalización, bordes y permisos. El texto T(n) es independiente de la implementación.
- **Decisión:** Aceptada.
- **Por qué:** permite reproducir los mismos casos sin usar la base local, las credenciales
  de demostración ni datos de terceros. No hay reglas decimales; pytest.approx no aplica.
- **Verificación:** las 69 pruebas unitarias nuevas pasan sin aplicación ni base de datos;
  catálogo y fixture conservan Unicode y los casos vacíos/no textuales previstos.

### Entrada 18 Mutaciones controladas y restauración

- **Prompt usado, resumen:** introducir un error por vez en una copia Git temporal, ejecutar
  las pruebas y restaurar cada archivo con git restore, conservando logs y hashes.
- **Resultado:** excluir el mínimo válido produjo 3 fallos; omitir el catálogo de prioridades,
  7 fallos; omitir los permisos de rol, 6 fallos. Los tres errores fueron detectados.
- **Decisión:** Aceptada.
- **Por qué:** comprueba que la suite rechaza tres implementaciones incorrectas concretas.
  Se usa un snapshot aislado para no restaurar ni modificar los cambios locales del usuario.
- **Verificación:** `scripts/verificar_mutaciones_s7.py`, logs y XML M-01/M-02/M-03,
  `mutaciones.json`; SHA-256 igual antes/después, snapshot limpio, 69 aprobadas al restaurar
  y producción original sin cambios. No se afirma una puntuación de mutación exhaustiva.

Resumen global de 18 entradas: 9 aceptadas, 7 aceptadas con cambios y 2 rechazadas.
