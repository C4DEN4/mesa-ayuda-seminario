# Plan de pruebas de la mesa de ayuda

La verificación combina pruebas de contrato, integración y abuso con SQLite temporal y cuentas
sintéticas. Cada prueba crea su propio estado; las pruebas no utilizan la base local ni servicios de IA.
La aceptación funcional del cliente se realiza después de validar los requisitos de semana 3.

## Alcance y criterios de salida

| Nivel | Riesgo que se comprueba | Evidencia |
|---|---|---|
| Contrato HU-01 | Tipos, espacios, límites inclusivos y prioridades inválidas | `tests/test_contrato.py` |
| Integración API | Creación, consulta, filtros, asignación y estados | Archivos `tests/test_api.py` y servicios |
| Seguridad | Acceso por rol y propietario, CSRF, inyección y XSS | Archivos de seguridad en `tests/` |
| Web | Formularios, estados vacíos y mensajes de error | Archivos web en `tests/` |
| Instalación | Comandos de README en un entorno limpio | Registro de verificación en `docs/evidencias/` |
| Calidad | Reglas E, F, B y S; dependencias auditadas | Configuración `pyproject.toml` y pipeline |

Se acepta un incremento cuando todas sus pruebas pasan sin cambiar las expectativas para acomodar el
código, el linter queda limpio o cada excepción está justificada y la auditoría no deja vulnerabilidades
conocidas sin tratar. El éxito automatizado no reemplaza una revisión de accesibilidad ni la entrevista.

## Casos del flujo principal

1. Un solicitante inicia sesión y registra «Sin red» con «Equipo sin conexión» y prioridad media.
   La API devuelve 201, identificador, versión 1 y estado abierto. Se crea un evento en la misma transacción.
2. Un coordinador asigna un técnico existente utilizando la versión vigente. La versión aumenta en uno.
3. El técnico asignado pasa el ticket a en_progreso. Un técnico distinto recibe 403.
4. El técnico registra una resolución de 10 a 2000 caracteres. El estado queda resuelto y se registra el evento.
5. El coordinador cierra el ticket. El sistema rechaza las modificaciones posteriores con 409.

## Casos negativos y límites

- Asunto de 3 y 120 caracteres; descripción de 10 y 2000: se aceptan ambos extremos.
- Valores inmediatamente inferiores o superiores, texto vacío, prioridad ajena al catálogo o tipos inválidos:
  400 o ValueError en el contrato puro; no hay escritura parcial.
- Solicitante que consulta un ticket ajeno o su historial: 404 para no revelar su existencia.
- Solicitante que asigna o cambia prioridad: 403. Un rol enviado en JSON no cambia el rol de sesión.
- Token CSRF ausente o incorrecto: 400 para operaciones mutables, incluido el inicio de sesión.
- Versión antigua después de otra actualización: 409 sin perder la modificación válida.
- Búsqueda con comillas o sintaxis SQL: se trata como dato, sin ampliar los resultados ni modificar tablas.
- Texto HTML en asunto o descripción: se escapa al mostrarlo en la web.
- Sexto intento de autenticación desde el mismo origen en menos de un minuto: 429.
- JSON que no es objeto, estado inválido, página negativa o recurso inexistente: error controlado.

## Ejecución y conservación de evidencia

```powershell
python -m pytest -v
python -m pytest --cov=mesa_ayuda --cov-report=term-missing
python -m ruff check .
python -m pip_audit -r requirements.txt
```

Los archivos `01_rojo.txt`, `02_verde.txt` y `03_refactor.txt` conservan el ciclo inicial real.
El rojo fue un error de importación por ausencia de la implementación, no una prueba de lógica fallida.
Los resultados finales se consultan en las evidencias posteriores y en GitHub Actions; no se deduce
el estado del pipeline a partir del resultado local.

## Revisión manual de aceptación

Antes de utilizar datos reales, un cliente o compañero valida los términos, permisos, prioridades y cierre.
El estudiante prueba navegación con teclado, foco visible, zoom al 200 % y tamaño móvil; registra fecha,
navegador, resultado y correcciones. El ensayo de sustentación debe durar como máximo diez minutos.
