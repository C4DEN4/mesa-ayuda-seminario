# Bitácora de prompts y verificación de requisitos

David Juliam Cadena Barrera · Mesa de ayuda para gestionar incidentes técnicos · 2026-11-26

Registro de instrucciones de trabajo formuladas y aplicadas por Codex en esta generación. No representa una entrevista ni un historial de mensajes enviados manualmente por el estudiante. Las decisiones documentadas requieren su revisión.

## P3-01 Preparar entrevista

**Herramienta:** Codex en modo agente.

**Instrucción exacta de trabajo:** Rol: analista de requisitos. Contexto: mesa de ayuda descrita en la propuesta S2. Tarea: elaborar un guion de al menos 15 minutos que permita validar registro, prioridades, responsables, estados y privacidad. Formato: bloques con duración y preguntas abiertas. Restricciones: no inventes respuestas ni consentimiento.

**Resumen de la respuesta:** Guion de 17 minutos con apertura, reporte actual, priorización, asignación, seguimiento y privacidad. Se distingue el objetivo de cada bloque. Se incluye permiso separado para grabar y usar una transcripción con IA.

**Qué se verificó:** Se comprobó que el guion cubre el alcance de la propuesta y la duración mínima de la guía. No se ejecutó la entrevista.

**Defectos o límites detectados:** La propuesta no aporta una entrevista ni consentimiento. Es una ausencia de evidencia, no una respuesta del cliente.

**Qué se corrigió:** Se conserva el guion como instrumento y se registra P-01; no se redacta una transcripción ficticia.

## P3-02 Extraer necesidades

**Herramienta:** Codex en modo agente.

**Instrucción exacta de trabajo:** Rol: analista. Contexto: texto de Actividad 2 S2. Tarea: extraer al menos seis necesidades con fragmentos textuales de esa propuesta. Formato: ID, necesidad, cita y tipo. Restricciones: etiqueta la fuente como propuesta, nunca como entrevista; señala inferencias.

**Resumen de la respuesta:** Siete necesidades con citas breves. Cinco describen el flujo central; seguimiento se deriva como historial. Privacidad se apoya en la declaración de no usar datos reales.

**Qué se verificó:** Se cotejó cada fragmento con la página 1 de Actividad 2. Se distinguió literalidad del texto y derivación de la solución.

**Defectos o límites detectados:** Una matriz que titulara la columna «cita del cliente» convertiría la propuesta en evidencia de entrevista sin respaldo.

**Qué se corrigió:** Se cambió a «cita de la propuesta S2» y se marcaron N-06 derivada y los controles técnicos como supuestos.

## P3-03 Definir historias y criterios

**Herramienta:** Codex en modo agente.

**Instrucción exacta de trabajo:** Rol: analista funcional. Contexto: N-01 a N-07 y contrato validar_incidente. Tarea: escribir nueve historias Como Quiero Para con dos escenarios Gherkin concretos, uno de error, por historia. Formato: ID, origen, historia y escenarios. Restricciones: no agregues notificaciones ni SLA; refleja los roles implementados como decisiones a validar.

**Resumen de la respuesta:** Nueve historias de registro, consulta, prioridad, asignación, avance, cierre, historial, filtros y sesión. Cada historia tiene un caso válido y uno de error. Se identifican límites y códigos observables.

**Qué se verificó:** Revisión INVEST de tamaño, independencia de valor y verificabilidad; cotejo de rutas y permisos con app.py y service.py.

**Defectos o límites detectados:** La propuesta no define cuatro prioridades ni quién cierra. Tampoco fija límites de caracteres.

**Qué se corrigió:** Se documentan como reglas del prototipo sujetas a P-02 y P-03, sin atribuirlas a un cliente.

## P3-04 Priorizar y trazar

**Herramienta:** Codex en modo agente.

**Instrucción exacta de trabajo:** Rol: revisor de requisitos. Contexto: nueve historias. Tarea: asignar MoSCoW con Must como máximo 60 por ciento y trazar necesidad, criterio y prueba. Formato: tablas y porcentaje calculado. Restricciones: ninguna historia sin origen; las pruebas previstas no se presentan como ejecutadas.

**Resumen de la respuesta:** Cinco Must, tres Should y una Could. El porcentaje es 5 dividido entre 9 por 100, 55,56 por ciento. La matriz enlaza cada necesidad con criterios positivos y de error.

**Qué se verificó:** Se contó el total y se recalculó la fracción. Se revisó cobertura de las nueve historias y de los cinco RNF.

**Defectos o límites detectados:** No se detectaron contradicciones numéricas en la matriz final. Una derivación técnica no equivale a confirmación del cliente.

**Qué se corrigió:** Se mantienen columnas de origen y la advertencia de validación para HU-09 y los RNF dimensionados.

## P3-05 Revisar defectos

**Herramienta:** Codex en modo agente.

**Instrucción exacta de trabajo:** Rol: auditor de requisitos. Contexto: documento y propuesta S2. Tarea: separar requisitos directos, derivados y preguntas sin respuesta; verificar términos medibles y límites inclusivos. Formato: tabla de defectos y correcciones. Restricciones: no inventar errores previos ni resultados de pruebas.

**Resumen de la respuesta:** Se identificó la falta de entrevista como omisión documental. Se localizaron decisiones por validar sobre rol de cierre y dimensionamiento. Se comprobó que los criterios usan datos y estados observables.

**Qué se verificó:** Comparación documental con S2 y con contratos reales. La verificación no constituye aprobación del cliente.

**Defectos o límites detectados:** No hay evidencia de entrevista; la gobernanza del cierre y el volumen esperado siguen abiertos.

**Qué se corrigió:** Se dejaron P-01 a P-06 y se separaron necesidades textuales de supuestos de diseño.

## Tabla resumen de defectos

| Tipo | Cantidad | Evidencia |
| --- | --- | --- |
| Invenciones incorporadas | 0 | No se incorporan requisitos sin fuente o etiqueta de derivación. |
| Ambigüedades pendientes | 3 | Rol de cierre; reglas de estado; volumen objetivo. |
| Contradicciones detectadas | 0 | No se afirma ausencia absoluta de contradicciones; revisión documental limitada. |
| Omisiones de evidencia | 1 | No hay transcripción ni consentimiento de entrevista. |

## Reflexión final

La IA permitió convertir la propuesta en elementos comprobables.
La mayor limitación fue que no existe una entrevista aportada.
Una cita de la propuesta no sustituye una voz del cliente.
Los criterios concretos ayudan a diseñar pruebas antes de programar.
Las reglas adicionales deben mostrarse como decisiones por validar.
La próxima entrevista debe resolver permisos y secuencia de cierre.
El autor deberá contrastar este borrador y explicar sus decisiones.
