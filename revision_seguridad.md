# Informe de revisión de código y seguridad

Proyecto: Mesa de ayuda · Estudiante: David Juliam Cadena Barrera  
Fecha: 2026-11-26 · Commit revisado antes de correcciones: `a351f9c`

## 1 Herramientas y criterios

Ruff 0.17.6 con reglas E,F,B,S en `pyproject.toml`; pytest 9.2.0 con pruebas de abuso;
pip-audit 2.10.1 sobre archivos de dependencias fijadas. Se revisó corrección, diseño,
legibilidad, acceso y los cinco puntos de seguridad de S6. Evidencias en `docs/evidencias/`.

| Punto | Aplicación y resultado |
|---|---|
| Inyección | SQLite con parámetros. Sentencias de actualización seleccionadas entre constantes internas. Prueba SQLi aprobada. |
| Secretos | Sin credenciales de servicio en archivos versionados; `.env` e `instance/` ignorados y `.env.example` disponible. Clave local aleatoria persistente fuera de Git. Barrido de patrones en historial sin coincidencias; no es garantía absoluta. |
| Contraseñas | Werkzeug scrypt con sal aleatoria; sin contraseña demo predeterminada; CLI solicita una propia de 12–128 caracteres. Prueba de hash/no texto plano aprobada. |
| Acceso | Rol obtenido de la BD, sesión firmada, solicitante ve solo sus tickets, solo técnico asignado actualiza, coordinador cierra. Pruebas de abuso aprobadas. |
| Dependencias | 8 dependencias de ejecución fijadas y auditadas sin vulnerabilidades conocidas; auditoría de desarrollo archivada por separado. |

## 2 Tabla de hallazgos

Líneas correspondientes al commit revisado, antes del formato final.

| Id | Archivo y línea | Problema y categoría | Severidad | Corrección | Commit |
|---|---|---|---|---|---|
| H-01 | `service.py:37` | Página enorme desborda offset SQLite; validación | Media | Página entre 1 y 1000000 | `1a66122` |
| H-02 | `app.py:76` | CSRF no ASCII provoca TypeError/500; validación | Media | Comparar bytes UTF-8 y devolver 400 | `a5221cd` |
| H-03 | `app.py:193` | Asignación sin técnico convierte None; validación | Media | Normalizar valor ausente y devolver 400 | `1cdf39d` |
| H-04 | `app.py:112` y `templates/base.html` | Error de Host usa url_for sin enrutador; manejo de errores | Media | Respuesta autónoma de texto 400 para SecurityError | `c67e238` |

Cada corrección se hizo en `fix/revision-seguridad`, con su prueba individual y diff revisado
antes del merge. Inicialmente 60/64 pruebas pasaban; después 64/64. Ruff queda sin avisos.
S101 se excluye solo en pruebas por el uso normal de `assert`; S105/S106 se excluyen allí
por contraseñas sintéticas de fixtures. No hay excepciones de esas reglas en producción.

## 3 Revisión con IA

Se encargó una revisión con criterios, hallazgos reproducibles, líneas y severidad, separando
problemas confirmados de sospechas. Encargo completo y resultados en [revision_ia.md](docs/revision_ia.md),
vinculados a entradas 6–9 de la bitácora.

| Hallazgo | Clasificación y verificación |
|---|---|
| Cuatro respuestas 500 ante entradas no válidas | Reales; cuatro regresiones conservadas y aprobadas tras corregir. |
| Consulta dinámica por elección de columna | Sospecha descartada: tres sentencias constantes, sin concatenación de entrada. Prueba de inyección aprobada. |
| Ausencia de restricciones de rol porque no se recibe rol en JSON | Descartada: el rol se consulta en BD; no se confía en el cliente. |

**Lo que la IA no encontró:** no se dispone de una revisión humana independiente del estudiante,
por lo que no se atribuye a una persona un hallazgo que no haya confirmado. Las pruebas del CLI
no forman parte de la cobertura unitaria; sus comandos básicos se verifican en instalación limpia.
La revisión automática y delegada no prueba la ausencia de otros defectos.

## 4 Pendientes

| Pendiente | Plan y razón |
|---|---|
| Validación humana de permisos y requisitos | Entrevista y revisión por estudiante; fuente actual es la propuesta S2. |
| Operación fuera de localhost | Configurar TLS, hosts, proxy, ACL de `instance/`, respaldos y monitoreo antes de exponer red. No se publicó una instancia con datos reales. |
| Mayor verificación operativa | Completar pruebas del CLI y medir concurrencia. El ensayo aislado con 1000 tickets y recuperación temporal está en evidencia 11; 82% de cobertura total no cubre todo el CLI. |

**Claves expuestas:** ninguna credencial de servicio detectada en el alcance revisado.
La contraseña de los fixtures es solo un dato sintético; no habilita una cuenta desplegada.
Referencias técnicas: [Flask seguridad](https://flask.palletsprojects.com/en/stable/web-security/)
y [SQLite parámetros](https://docs.python.org/3.13/library/sqlite3.html).
