# Mesa de ayuda

[![Calidad y pruebas](https://github.com/C4DEN4/mesa-ayuda-seminario/actions/workflows/ci.yml/badge.svg)](https://github.com/C4DEN4/mesa-ayuda-seminario/actions/workflows/ci.yml)

## 1 Qué es

Aplicación web académica para registrar, consultar, priorizar, asignar, resolver y cerrar
incidentes técnicos. Basada en la propuesta de la actividad 2 de semana 2. Incluye interfaz
adaptable a móviles, API JSON, acceso por roles, historial y control de cambios simultáneos.
La IA apoyó el desarrollo y la revisión; la aplicación funciona sin conectarse a un modelo de IA.

**Alcance académico:** los requisitos se derivaron de la propuesta, sin entrevista de cliente
disponible. Las citas documentales y los supuestos están distinguidos en los entregables de
semana 3. El prototipo es ejecutable; la validación con cliente sigue pendiente.

![Bandeja con datos sintéticos](docs/evidencias/capturas/bandeja.jpg)

## 2 Requisitos

Python 3.11 o 3.13, pip y Git. Probado localmente en Windows con Python 3.13;
el pipeline comprueba Python 3.11 y 3.13 en Linux. No requiere Node, Docker, claves de IA ni
un servidor de base de datos. Las dependencias de ejecución y desarrollo tienen versiones
fijadas en `requirements.txt` y `requirements-dev.txt`.

## 3 Instalación

En PowerShell, desde una carpeta de trabajo:

```powershell
git clone https://github.com/C4DEN4/mesa-ayuda-seminario.git
cd mesa-ayuda-seminario
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m mesa_ayuda init
.\.venv\Scripts\python.exe -m mesa_ayuda demo
```

El último comando pide una contraseña local de 12 a 128 caracteres y crea tres cuentas
ficticias: `demo.solicitante`, `demo.tecnico` y `demo.coordinador`. No existe una contraseña
predeterminada ni se guarda en texto plano. `demo` requiere una base sin usuarios y rechaza
una segunda carga. Para una instalación sin datos demo, omitir `demo` y crear cuentas:

```powershell
.\.venv\Scripts\python.exe -m mesa_ayuda create-user --username coordinacion --role coordinador
.\.venv\Scripts\python.exe -m mesa_ayuda create-user --username soporte --role tecnico
.\.venv\Scripts\python.exe -m mesa_ayuda create-user --username solicitante --role solicitante
```

En Linux/macOS se usan los mismos comandos sustituyendo `.\.venv\Scripts\python.exe`
por `.venv/bin/python`. Para ejecutar sin herramientas de desarrollo basta instalar
`-r requirements.txt`. Los comandos de instalación, inicialización y pruebas se verificaron
en una copia limpia; evidencia en [09_instalacion_limpia.txt](docs/evidencias/09_instalacion_limpia.txt).

## 4 Ejecución

```powershell
.\.venv\Scripts\python.exe -m mesa_ayuda serve
```

Abrir [http://127.0.0.1:5000](http://127.0.0.1:5000). El servidor Waitress escucha únicamente
en el equipo local. `--port 5050` permite cambiar de puerto. El repositorio público contiene
el código y los entregables; **no es un servicio web alojado públicamente**.

El solicitante registra y ve sus incidentes. El coordinador consulta todos, ajusta prioridad,
asigna técnicos y confirma el cierre. El técnico ve la bandeja de soporte y solo actualiza
los incidentes asignados. Flujo: abierto → en progreso → resuelto → cerrado. Se requiere
técnico antes de iniciar y una solución de 10 a 2000 caracteres antes de resolver.
Los tickets cerrados quedan inmutables. Cada cambio exige la versión actual y registra un evento.

La base y la clave de sesión se generan en `instance/` (ignorada por Git). La clave persiste
entre reinicios. `.env.example` describe las variables opcionales; **no se carga .env
automáticamente**. Para una exposición HTTPS futura se debe configurar dominio, TLS, hosts,
copias de seguridad y permisos del directorio según [despliegue](docs/despliegue.md).

### API de sesión

La API usa la misma sesión del formulario `/login`. Tras iniciar sesión, `GET /api/session`
devuelve el token CSRF. Enviar ese valor en `X-CSRF-Token` en cada POST/PATCH; conservar
la cookie de sesión. No enviar contraseñas ni tokens por URLs.

| Método | Ruta | Operación |
|---|---|---|
| GET | `/api/session` | Usuario y token CSRF de su sesión |
| GET/POST | `/api/tickets` | Listar o crear incidente |
| GET | `/api/tickets/1` | Consultar detalle autorizado |
| GET | `/api/tickets/1/historial` | Historial autorizado |
| PATCH | `/api/tickets/1/prioridad` | `{"valor":"alta","version":1}` |
| PATCH | `/api/tickets/1/asignacion` | `{"valor":2,"version":2}` |
| PATCH | `/api/tickets/1/estado` | `{"valor":"en_progreso","version":3}` |
| PATCH | `/api/tickets/1/resolucion` | `{"valor":"Se restauró la conexión","version":4}` |
| GET | `/health` | Salud del proceso y base de datos |

Filtros GET: `estado`, `prioridad`, `q` (subcadena de asunto) y `page`. Máximo 25 filas por
página, páginas 1 a 1000000. La versión se obtiene del detalle y aumenta tras cada cambio.
Códigos: 201 creado; 200 consulta/cambio; 400 validación/CSRF; 401 sesión ausente; 403 rol;
404 inexistente/no visible; 409 estado o versión; 413 cuerpo > 16 KiB; 415 tipo de contenido no admitido;
429 intentos de login; 503 base no disponible. Ver [diseño](docs/semana4/) para trazabilidad.

## 5 Pruebas

```powershell
.\.venv\Scripts\python.exe -m pytest --cov=mesa_ayuda --cov-report=term-missing -q
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe -m pip_audit -r requirements.txt
.\.venv\Scripts\python.exe docs/semana4/verificar_matriz.py
.\.venv\Scripts\python.exe scripts/verificar_operacion.py
```

Resultado local documentado: **64 pruebas aprobadas, 82% de cobertura total**, sin avisos
de Ruff ni vulnerabilidades conocidas en las 8 dependencias de ejecución al comprobarlas.
La cobertura del CLI no forma parte de las pruebas unitarias; sus comandos básicos se
comprobaron en la instalación limpia. La ausencia de avisos no garantiza ausencia de defectos.

Se prueban contratos, límites, roles, acceso a tickets ajenos, inyección SQL, escape HTML,
CSRF, bloqueo por intentos, versiones y flujo completo. Evidencias: [plan](docs/plan_pruebas.md),
[pruebas](docs/evidencias/05_pruebas_finales.txt), [revisión](revision_seguridad.md) y
[pipeline](https://github.com/C4DEN4/mesa-ayuda-seminario/actions).

### Actividad de pruebas de semana 7

La suite actual tiene **133 casos aprobados**: 64 históricos y 69 unitarios nuevos sobre
tres funciones, con particiones, valores límite y tablas de decisión. La cobertura local
sigue en 82 %. Los tres errores deliberados del ensayo de mutación fueron detectados y
restaurados en una copia temporal; el código de la aplicación original no se modificó.

- [Registro completo de pruebas](registro_pruebas.md), en la raíz del repositorio.
- [Suite nueva](tests/semana7/), con fixture sintético y esperados independientes de producción.
- [Índice de la actividad y evidencias](docs/semana7_pruebas/README.md).
- [Registro en PDF](docs/semana7_pruebas/Registro_Pruebas_S7_David_Cadena.pdf).

```powershell
python -m pytest tests/semana7 -v
python scripts/verificar_mutaciones_s7.py
```

La entrevista y la validación humana de roles/límites siguen pendientes; el registro indica
cuáles son reglas provisionales del prototipo.

La [verificación operacional](docs/evidencias/11_operacion.json) cargó 1000 tickets
y midió 30 consultas WSGI locales: mediana 1,31 ms y máximo 2,59 ms. También recuperó
un respaldo SQLite y comprobó conteos, integridad e historial. Es una medición secuencial
sin red ni usuarios concurrentes; no representa latencia de Internet ni un RTO de producción.

## 6 Estructura

```text
mesa_ayuda/         Dominio, persistencia, servicio, web/API, CLI y vistas
tests/             Pruebas de contrato, API, web y seguridad
docs/semana3/      Requisitos y bitácora documental
docs/semana4/      Diseño, ADR, diagramas y verificación de matriz
docs/semana7/      Informe final y diapositivas en PDF
docs/evidencias/   Salidas reales de herramientas y capturas sintéticas
docs/              Plan de pruebas, despliegue, operación y sustentación
bitacora_ia.md      Decisiones y verificaciones de IA
revision_seguridad.md Informe de revisión y correcciones
.github/workflows/ Pipeline para Python 3.11 y 3.13
```

Los archivos originales suministrados en semana2 se mantienen fuera del repositorio.
La propuesta se resume y referencia en la documentación. Los entregables editables y
sus PDFs están agrupados por semana. Índice y pendientes: [ENTREGA.md](ENTREGA.md).

## 7 Uso de IA

OpenAI Codex apoyó análisis, requisitos, diseño, implementación, pruebas, revisión y redacción.
Se registraron decisiones aceptadas, ajustadas y rechazadas en [bitacora_ia.md](bitacora_ia.md).
El historial conserva pruebas antes del código (`ac5d55c`), implementación en verde
(`f34c0ea`) y refactor sin cambiar pruebas (`1f71b6c`). La revisión de seguridad se realizó
en rama separada, se examinó el diff y se integró tras verificar sus regresiones.

Los documentos distinguen las acciones del agente de las validaciones humanas pendientes.
No se simulan entrevistas ni resultados de ejecución. No se ingresa información sensible
en la demo ni se envía su contenido a un modelo de IA.

## 8 Autor y licencia

David Juliam Cadena Barrera. Seminario de ingeniería de software, 2026.
Código y documentación original bajo licencia [MIT](LICENSE). La publicación del nombre
del autor y del repositorio público fue indicada expresamente por el autor.

## Funcionalidad de la semana 5

HU-01. Como solicitante quiero registrar un incidente para obtener un número de seguimiento.

Contrato: `validar_incidente(asunto: str, descripcion: str, prioridad: str = "media") -> dict[str, str]`.
Devuelve un diccionario nuevo con asunto y descripción recortados y prioridad validada.
No persiste datos ni modifica entradas. Admite asunto de 3 a 120 caracteres y descripción de
10 a 2000 después de quitar espacios exteriores. Prioridades: baja, media, alta y critica.
Rechaza tipos diferentes de str y límites inválidos con ValueError. No infiere urgencia con IA.

1. `validar_incidente("Sin red", "Equipo sin conexión")` devuelve
   `{"asunto": "Sin red", "descripcion": "Equipo sin conexión", "prioridad": "media"}`.
2. `validar_incidente("  VPN  ", "  No conecta la VPN  ", "alta")` devuelve
   `{"asunto": "VPN", "descripcion": "No conecta la VPN", "prioridad": "alta"}`.
3. `validar_incidente("", "Equipo sin conexión")` lanza ValueError.

Dado un solicitante autenticado y los datos del ejemplo 1, cuando registra el incidente,
entonces recibe 201, un identificador y estado abierto. Dado asunto vacío, cuando registra,
entonces recibe 400 y no se crea ningún ticket.

Ejecutar: `python -m pytest -v`.
