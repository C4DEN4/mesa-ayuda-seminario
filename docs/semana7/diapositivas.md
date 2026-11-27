# Sustentación de la mesa de ayuda

David Juliam Cadena Barrera

Duración propuesta: diez minutos. Ocho diapositivas.

## 1 Un incidente con seguimiento

Problema y usuario

- **Problema**: Los reportes informales pierden prioridad, responsable y seguimiento.
- **Respuesta**: Un ticket reúne asunto, descripción, estado e historial de atención.
- **Usuarios**: Solicitante, técnico y coordinador en una pequeña organización.

Fuente: propuesta de semana 2 y docs/semana3. Alcance sujeto a entrevista de validación.

## 2 Una aplicación local por capas

Arquitectura y decisión

- **Flask + HTML**: La web y la API comparten reglas de acceso y de negocio.
- **Servicio + contrato**: Validación, permisos, versiones y ciclo de vida controlado.
- **SQLite + Waitress**: Una instancia local; instalación sencilla y menor carga operativa.

Evidencia: mesa_ayuda/app.py, service.py, domain.py, db.py y ADR de docs/semana4.

## 3 La IA ayuda a proponer

Requisitos y diseño

- **Requisitos**: Historias y criterios derivados de la propuesta. Sin citas de cliente inventadas.
- **Diseño**: Alternativas comparadas y ADR. El control aritmético corrigió un total: C pasó de 50 a 51.
- **Control**: Cada función y dato necesita origen o una justificación técnica declarada.

Evidencia: docs/semana3, docs/semana4 y bitacora_ia.md. Entrevista aún pendiente.

## 4 Las pruebas dejan rastro

Construcción y pruebas

- **ac5d55c  /  rojo**: Contrato y pruebas antes de existir mesa_ayuda: falla de importación registrada.
- **f34c0ea  /  verde**: Implementación del contrato con catorce casos aprobados.
- **1f71b6c  /  refactor**: Extracción de validación de texto y constantes; mismas pruebas aprobadas.

Evidencia: tests/test_contrato.py y docs/evidencias/01_rojo.txt, 02_verde.txt, 03_refactor.txt.

## 5 Una entrada inesperada reveló un fallo

Verificación real del código con IA

- **Propuesta inicial**: compare_digest sobre texto asumía tokens ASCII. Un token con ñ generaba TypeError.
- **Prueba que falló**: POST con CSRF no ASCII devolvió 500. Debía rechazar el token con un error 400 controlado.
- **Corrección**: Comparar bytes de forma segura; commit a5221cd. La misma prueba pasó sin cambiar su expectativa.

Evidencia: docs/revision_ia.md, 04_revision_inicial.txt y test_csrf_no_ascii_se_rechaza_con_error_controlado.

## 6 Permisos en el servidor

Seguridad despliegue y mantenimiento

- **Seguridad**: Propietario y rol, CSRF, parámetros SQL, scrypt y control de versión.
- **Pruebas**: 64 aprobadas. Ruff sin avisos; ocho dependencias de ejecución sin avisos conocidos en pip-audit.
- **Operación**: 1000 tickets, 30 consultas WSGI: máximo 2,59 ms. Backup temporal restaurado y verificado.

Evidencia: revision_seguridad.md, Actions y 11_operacion.json. Medición local sin red ni concurrencia; no es RTO de producción.

## 7 La evidencia debe ser auténtica

Decisión ética aplicada

- **Datos**: Cuentas y tickets sintéticos. No introducir contraseñas ni información de terceros.
- **Dilema**: Una tabla completa con citas inventadas ocultaría la falta de entrevista.
- **Decisión**: Identificar supuestos, pedir validación y declarar el apoyo de IA.

Ley 1581 de 2012: finalidad y autorización para uso real. No se afirma cumplimiento integral certificado.

## 8 El siguiente paso es validar

Estado y preparación de la entrega

- **Listo**: Código, pruebas, historial, documentos y materiales de sustentación en el repositorio.
- **Revisar**: Resultados finales y pipeline enlazados; alcance y decisiones que el estudiante debe explicar.
- **Pendiente humano**: Entrevista y permiso, validación, ensayo de diez minutos, sustentación y evaluaciones.

https://github.com/C4DEN4/mesa-ayuda-seminario  |  Abrir README y docs/sustentacion.md.
