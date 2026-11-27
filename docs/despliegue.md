# Guía de instalación y despliegue local

El proyecto se distribuye como código en GitHub. Su servidor WSGI se ejecuta en el equipo local,
escuchando únicamente en 127.0.0.1. Publicar el repositorio no publica una aplicación accesible por Internet.
Se requiere Python 3.11 o posterior, Git y acceso a PyPI para instalar las versiones fijadas.

## Instalación en una carpeta nueva

```powershell
git clone https://github.com/C4DEN4/mesa-ayuda-seminario.git
cd mesa-ayuda-seminario
python -m venv .venv
./.venv/Scripts/python.exe -m pip install -r requirements-dev.txt
./.venv/Scripts/python.exe -m pip install --no-deps -e .
./.venv/Scripts/python.exe -m pytest -q
./.venv/Scripts/python.exe -m ruff check .
./.venv/Scripts/python.exe -m pip_audit -r requirements.txt
```

En Linux o macOS se usa `.venv/bin/python` en lugar de `./.venv/Scripts/python.exe`.
No es necesario activar el entorno para ejecutar estos comandos con su ruta completa.

## Inicialización y demostración

```powershell
./.venv/Scripts/python.exe -m mesa_ayuda init
./.venv/Scripts/python.exe -m mesa_ayuda demo
./.venv/Scripts/python.exe -m mesa_ayuda serve
```

El comando demo pide una contraseña local de 12 a 128 caracteres y genera tres alias sintéticos:
`demo.solicitante`, `demo.tecnico` y `demo.coordinador`. La contraseña no se guarda en código ni se muestra
en el repositorio. El comando rechaza una base que ya tenga usuarios para evitar sobrescribir datos.
Abrir [la aplicación local](http://127.0.0.1:5000). Detener el servidor con Ctrl+C.

Para crear una cuenta individual:

```powershell
./.venv/Scripts/python.exe -m mesa_ayuda create-user --username soporte.demo --role tecnico
```

La contraseña se solicita de forma oculta. Los roles válidos son solicitante, tecnico y coordinador.
Los datos y la clave de sesión local quedan en `instance/`, excluida de Git. No subir esa carpeta.

## Configuración

| Variable | Uso |
|---|---|
| MESA_SECRET_KEY | Clave de firma de sesión. Si falta, se crea una clave local persistente en instance/session.key. |
| MESA_HTTPS | Con valor 1 obliga al navegador a enviar la cookie de sesión solo por HTTPS. |

Un archivo `.env.example` documenta los nombres; la aplicación no carga `.env` automáticamente.
Configurar las variables en el proceso o en el gestor de servicios. No poner una clave en el historial del shell.
El valor de MESA_HTTPS debe corresponder al transporte real; activarlo en HTTP local impide la sesión.

## Comprobación posterior

Abrir `/health` y confirmar `{"status":"ok"}`. Iniciar sesión con una cuenta sintética y completar registro,
asignación, resolución y cierre. Confirmar el historial y ejecutar nuevamente las pruebas después de actualizar.
Guardar la revisión de código y el número de commit junto al registro de instalación.

## Antes de habilitar acceso de red

Esta entrega no incluye un despliegue de producción. Para una futura instalación pública se requiere definir
dominio y alojamiento, añadir el host a TRUSTED_HOSTS, disponer de proxy TLS y configurar correctamente la
confianza del proxy; el servidor local actual se enlaza a loopback. También se deben establecer control de
acceso operativo, respaldo y recuperación, registro seguro, presupuesto y política de datos personales.
La [documentación de seguridad de Flask](https://flask.palletsprojects.com/en/stable/web-security/)
explica cookies, CSRF, encabezados y validación de Host. Estas tareas son condiciones para ese entorno futuro.

## Actualización y reversión

Detener el servidor antes de respaldar y actualizar. Conservar el commit anterior y una copia íntegra de
`instance/` fuera del repositorio. Instalar dependencias del commit nuevo, ejecutar las verificaciones y
comprobar `/health`. Si falla, volver al checkout anterior y restaurar la copia compatible antes de arrancar.
No se ofrece una migración automática de esquemas entre versiones; cualquier cambio de esquema requiere
un plan y prueba de restauración antes de aplicarse a datos de uso real.
