# Resultados de la entrega

Proyecto: Mesa de ayuda para gestionar incidentes técnicos.  
Autor: David Juliam Cadena Barrera. Fecha local: 26 de noviembre de 2026.

Repositorio público: [C4DEN4/mesa-ayuda-seminario](https://github.com/C4DEN4/mesa-ayuda-seminario).
Ejecuciones verificables: [GitHub Actions](https://github.com/C4DEN4/mesa-ayuda-seminario/actions).

## Archivos para cada actividad

| Semana | Producto | Ubicación |
|---|---|---|
| 3 | Informe vigente 1.3 con ocho secciones, nueve HU, criterios, RNF, trazabilidad y Anexo A simulado | [PDF](docs/semana3/Cadena_Barrera_David_Juliam_S3_Requisitos_v1.3.pdf) · [Word](docs/semana3/Cadena_Barrera_David_Juliam_S3_Requisitos_v1.3.docx) |
| 3 | Bitácora de prompts y verificación documental | [PDF](docs/semana3/Cadena_Barrera_David_Juliam_S3_Bitacora.pdf) · [Word](docs/semana3/Cadena_Barrera_David_Juliam_S3_Bitacora.docx) |
| 4 | Diseño, matriz, ADR, C4, modelo y API | [PDF](docs/semana4/Cadena_Barrera_David_Juliam_S4_Diseno.pdf) · [Word](docs/semana4/Cadena_Barrera_David_Juliam_S4_Diseno.docx) |
| 5 | Funcionalidad HU-01, pruebas previas, implementación y refactor | [Índice S5](docs/semana5/README.md) · [Contrato](README.md#funcionalidad-de-la-semana-5) · [Bitácora](bitacora_ia.md) |
| 6 | Incremento revisado, seguridad, docstrings y README probado | [Índice S6](docs/semana6/README.md) · [Informe](revision_seguridad.md) |
| 7 | Entrega integradora indicada en la carpeta recibida | [Informe final PDF](docs/semana7/Cadena_David_S7_Informe_Final.pdf) · [8 diapositivas PDF](docs/semana7/Cadena_David_S7_Sustentacion.pdf) |

La guía recibida dentro de Semana 7 llama a esta última actividad proyecto final de
semana 10. Se atendió su contenido como entrega integradora. Las fuentes editables,
diagramas y guiones están junto a cada PDF. Los originales del curso se conservaron
sin modificar en las carpetas de la entrega recibida y no se publicaron como material propio.

## Implementación lista

- Web Flask y SQLite con instalación local, sin servicios de pago ni claves de IA.
- Acceso de solicitante, técnico y coordinador; contraseñas scrypt.
- Registro, consulta, búsqueda, filtros y páginas de 25 incidentes.
- Asignación, prioridad, resolución, cierre e historial transaccional.
- Control de versión ante cambios simultáneos; restricciones de rol en el servidor.
- CSRF, escape HTML, consultas parametrizadas, cabeceras y limitación de login.
- API JSON y CLI para inicialización, usuarios, datos sintéticos y servidor Waitress.
- Interfaz verificada en escritorio y detalle móvil; [capturas](docs/evidencias/capturas/).

## Comprobaciones ejecutadas

| Comprobación | Resultado y evidencia |
|---|---|
| Pruebas automatizadas | [64 aprobadas; cobertura total 82%](docs/evidencias/05_pruebas_finales.txt) |
| Linter E F B S | [Sin avisos](docs/evidencias/06_linter.txt) |
| Auditoría de ejecución | [8 dependencias, 0 vulnerabilidades conocidas](docs/evidencias/07_auditoria_dependencias.json) |
| Auditoría de desarrollo | [41 dependencias, 0 vulnerabilidades conocidas](docs/evidencias/08_auditoria_desarrollo.json) |
| Instalación limpia | [Dependencias, init, ayuda y 64 pruebas aprobadas](docs/evidencias/09_instalacion_limpia.txt) |
| Navegador | [Registro, asignación, atención, resolución, cierre y móvil](docs/evidencias/10_navegador.md) |
| Pipeline remoto | [Ejecución confirmada en verde](https://github.com/C4DEN4/mesa-ayuda-seminario/actions/runs/45937464740) con Python 3.11 y 3.13 |
| Diseño | [Matriz comprobada por código](docs/semana4/verificacion_matriz.json) |
| Rendimiento y recuperación | [1000 tickets, 30 listados y respaldo restaurado con integridad correcta](docs/evidencias/11_operacion.json) |

La cobertura no incluye pruebas unitarias completas del CLI. No se ha realizado una
auditoría de accesibilidad completa, prueba de penetración ni despliegue público del servidor.
La publicación del código en GitHub sí se realizó.

## Lo que requiere revisión o participación del estudiante

1. Realizar la entrevista de al menos 15 minutos con cliente o compañero y solicitar
   autorización antes de grabar o usar la transcripción con IA. La Actividad 2 de S2
   contiene la propuesta, no una entrevista. Se preparó el [guion](docs/semana3/guion_entrevista.md).
2. Validar roles, límites, estados y objetivos técnicos. Las citas actuales se identifican
   como citas simuladas del Anexo A derivado de la propuesta; no se presentan como palabras
   de un cliente entrevistado. La versión vigente del informe es la 1.3.
3. Contrastar el informe con `informe_final_integrador.md` del docente si se obtiene:
   la plantilla mencionada por la guía no estaba entre los archivos recibidos.
4. Revisar el código y los documentos para poder explicarlos y asumir sus decisiones.
   La bitácora declara qué produjo y verificó el agente.
5. Ensayar la [sustentación](docs/sustentacion.md) en 10 minutos y realizarla en vivo.
   Autoevaluación y coevaluación se completan después con los formatos del docente.
6. Subir los archivos a la plataforma académica. Se publicaron en GitHub; no se accedió
   a la cuenta del campus ni se efectuó una entrega a nombre del estudiante.

No se inventaron entrevistas, consentimiento, ensayos, aceptación de cliente ni errores
de IA para satisfacer una rúbrica. Se conservan las pruebas fallidas y los commits reales
de sus correcciones. La guía de verificación exige errores de tres fases distintas; hay
fallos ejecutables de construcción y de cálculo de diseño, mientras que en requisitos
se documenta el límite de evidencia de la entrevista ausente. Conviene revisar ese criterio
con el docente sin presentar una validación documental como una entrevista realizada.

## Para abrir mañana

Seguir [instalación y ejecución en README](README.md#3-instalación). El comando `demo`
pide una contraseña elegida localmente; ninguna contraseña aparece publicada. Todos los
datos de demostración son sintéticos. El código usa la hora UTC expresamente etiquetada;
los documentos de trabajo usan America/Bogota.
