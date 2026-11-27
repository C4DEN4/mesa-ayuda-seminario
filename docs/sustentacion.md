# Guion para sustentar la mesa de ayuda

La presentación propuesta dura diez minutos y utiliza ocho diapositivas. Es un guion de preparación;
el estudiante debe ensayarlo, validar su comprensión y explicar el código con sus propias palabras.
No se ha realizado una sustentación ni una entrevista en nombre del estudiante.

| Diapositiva | Tiempo | Evidencia que conviene abrir |
|---|---|---|
| 1 Problema y alcance | 1:00 | `docs/propuesta.md` y requisitos de semana 3 |
| 2 Arquitectura y roles | 1:00 | ADR y diagramas de semana 4; `mesa_ayuda/service.py` |
| 3 IA en requisitos y diseño | 1:00 | Necesidades con fuente y matriz de arquitectura |
| 4 IA en construcción y pruebas | 1:00 | `git log --oneline`; tres commits rojo/verde/refactor |
| 5 Verificación con evidencia | 2:00 | `tests/test_contrato.py` y registros 01, 02 y 03 |
| 6 Seguridad y operación | 2:00 | Informe de seguridad, pruebas de abuso, pipeline y `/health` |
| 7 Decisión ética aplicada | 1:00 | Ausencia de entrevista declarada y cuentas sintéticas |
| 8 Estado y siguiente paso | 1:00 | README, pendientes y enlace al repositorio |

## Demostración local de dos minutos

Preparar el entorno antes de empezar; no mostrar contraseñas. Abrir el navegador con una cuenta sintética,
registrar un ticket válido y mostrar su número. Usar la cuenta del coordinador para asignarlo; con el técnico,
pasarlo a en progreso y escribir la resolución. Volver al coordinador para cerrarlo. Mostrar eventos y versión.
En terminal, ejecutar `python -m pytest -q`. Si el equipo o Internet falla, abrir los registros reales de
`docs/evidencias/`, aclarando que son evidencia de la ejecución registrada, no de una ejecución en vivo.

## Preguntas de preparación

**¿Qué impide ver un ticket ajeno?** `get_ticket` verifica el propietario para solicitantes y devuelve 404.
La lista aplica el mismo filtro; el historial autoriza antes de leer eventos. Los roles se leen de la base,
no de un campo enviado por el navegador.

**¿Por qué SQLite?** El prototipo es local, de una sola instancia y pequeño; evita operar otro servicio.
Si cambian concurrencia, volumen o disponibilidad, se debe revisar el ADR y evaluar una base servidor.

**¿Qué comprueba el rojo inicial?** Que las pruebas existían antes del módulo. Falló la importación del
paquete ausente; no demuestra que una función implementada calculase mal. Después pasaron 14 casos.

**¿Cómo se evita perder una actualización?** Cada ticket lleva una versión. El UPDATE incluye id y versión;
si otra escritura la cambió, se devuelve 409 y no se registra un evento de una actualización rechazada.

**¿Por qué CSRF además de sesión?** La cookie identifica al usuario, pero el navegador la adjunta a
peticiones. Un token comparado en el servidor aporta una comprobación adicional de origen del formulario.

**¿Qué hizo la IA y qué falta validar por una persona?** El agente apoyó diseño, código, pruebas y documentos.
El estudiante debe revisar, asumir y explicar las decisiones; la entrevista y la aceptación del cliente no
se reemplazan por texto generado. No se atribuyen entrevistas ni revisión humana a quien no las realizó.

**¿Puede funcionar sin el asistente?** Sí. En ejecución utiliza Flask, SQLite y Waitress; no requiere una API
de un modelo de lenguaje. El código, las pruebas y los planes quedan en el repositorio.

**¿Qué falta para producción?** Alojamiento, TLS, configuración de hosts y proxy, acceso operativo,
respaldo probado, política de datos y requisitos validados. El repositorio público no equivale a un hosting.

## Tareas personales antes de entregar

Realizar la entrevista de al menos quince minutos con un cliente o compañero y su permiso de uso con IA;
reemplazar los supuestos por necesidades respaldadas. Verificar la plantilla final del docente, ensayar
con cronómetro, preparar cuatro minutos de preguntas y completar autoevaluación y coevaluación cuando
se publiquen sus formatos. La nota de comunicación se evalúa en vivo, no mediante estos archivos.
