# Semana 7: suite formal y registro de pruebas

Esta carpeta corresponde a **Tarea_Semana_7.pdf: suite de pruebas generada con IA**.
Es una actividad distinta del informe final integrador preparado anteriormente.

Autor: David Juliam Cadena Barrera. Fecha de preparación: 2026-11-29.
Las fechas de ejecución reales permanecen en los logs y XML.

## Entrega

- [Registro de pruebas](../../registro_pruebas.md), guardado en la raíz como pide la plantilla.
- [Registro en PDF](Registro_Pruebas_S7_David_Cadena.pdf).
- [Pruebas unitarias nuevas](../../tests/semana7/test_reglas.py) y [fixture sintético](../../tests/semana7/conftest.py).
- [69 casos y esperados completos](casos.json).
- [Borrador de IA original](propuesta_ia_inicial.py.txt), [revisión de nueve propuestas](revision_propuestas.json)
  y [revisión de cada caso final](revision_casos.csv).
- [Bitácora raíz](../../bitacora_ia.md), entradas 15 a 18.
- [Script de mutaciones](../../scripts/verificar_mutaciones_s7.py).

## Resultados comprobados

| Verificación | Resultado |
|---|---|
| Nuevos casos | 69: R1 47, R2 13, R3 9 |
| Suite completa | 133 aprobados en 34,81 s en la ejecución local guardada |
| Cobertura de líneas | 82 %; CLI sin cobertura unitaria |
| Estilo y reglas de seguridad Ruff | Sin avisos |
| Mutación M-01: mínimo excluido | 3 fallos, restaurada |
| Mutación M-02: catálogo omitido | 7 fallos, restaurada |
| Mutación M-03: permisos omitidos | 6 fallos, restaurada |
| Archivos originales de producción | Hashes sin cambios |

Las tres funciones probadas son `validar_incidente`, `_texto` para resolución y `require_role`.
La tabla de decisión R1 incluye las ocho combinaciones de validez de asunto/descripción/prioridad.
La lista de roles es categórica: no tiene límites numéricos. No hay decimales; `pytest.approx` no aplica.

## Ejecución

Desde la raíz con el entorno de desarrollo instalado:

```powershell
python -m pytest tests/semana7 -v
python -m pytest -v --cov=mesa_ayuda --cov-report=term-missing
python -m ruff check .
python scripts/verificar_mutaciones_s7.py
```

El script de mutaciones crea un repositorio temporal bajo `../tmp`, no copia `instance/`,
introduce un error por vez, ejecuta las 69 pruebas y usa `git restore --source=HEAD -- archivo`
solo sobre ese snapshot. Cada hash debe coincidir después de restaurar.

## Evidencias

- [Base correcta antes de mutaciones](evidencias/02_mutaciones_base.txt).
- [M-01](evidencias/M-01_fallo.txt), [M-02](evidencias/M-02_fallo.txt) y [M-03](evidencias/M-03_fallo.txt).
- [Restauración correcta](evidencias/03_mutaciones_restaurado.txt) y [hashes y resultados](evidencias/mutaciones.json).
- [Suite completa](evidencias/04_suite_completa.txt), [JUnit](evidencias/suite_completa.xml) y [Ruff](evidencias/05_linter.txt).

## Límites académicos

Los contratos se apoyan en historias y reglas documentadas del prototipo; no en una entrevista real.
P-01/P-02/P-03 siguen pendientes. Los agentes realizaron la revisión técnica y las ejecuciones;
el estudiante debe leer, comprender y aprobar el trabajo antes de presentarlo. Los tres errores
deliberados no se presentan como defectos reales descubiertos en producción ni como una prueba
exhaustiva de la sensibilidad de todos los casos.
