"""CLI: inicialización, cuentas sintéticas y servidor WSGI local."""

import argparse
import getpass
import sqlite3

from waitress import serve

from .app import create_app
from .db import create_user, get_db
from .service import create_ticket, update_ticket


def main():
    """Ejecuta CLI; solicita contraseñas de forma oculta y devuelve errores sin traceback."""
    parser = argparse.ArgumentParser(description="Mesa de ayuda académica")
    parser.add_argument("command", choices=["init", "demo", "create-user", "serve"])
    parser.add_argument("--username")
    parser.add_argument("--role", choices=["solicitante", "tecnico", "coordinador"])
    parser.add_argument("--port", type=int, default=5000)
    args = parser.parse_args()
    app = create_app()
    if args.command == "serve":
        print(f"Mesa de ayuda en http://127.0.0.1:{args.port}")
        serve(app, host="127.0.0.1", port=args.port)
        return
    try:
        with app.app_context():
            if args.command == "create-user":
                create_user(
                    args.username, getpass.getpass("Contraseña (12 a 128 caracteres): "), args.role
                )
                print("Cuenta creada")
            elif args.command == "demo":
                seed_demo(getpass.getpass("Contraseña local para las tres cuentas demo: "))
                print("Demo creada. Alias: demo.solicitante, demo.tecnico, demo.coordinador")
            else:
                print("Esquema inicializado sin borrar datos")
    except (ValueError, sqlite3.IntegrityError) as error:
        parser.exit(1, f"No se pudo completar: {error}\n")


def seed_demo(password: str):
    """Carga datos ficticios solo en una BD sin usuarios; lanza ValueError si ya hay cuentas."""
    db = get_db()
    if db.execute("SELECT count(*) FROM users").fetchone()[0]:
        raise ValueError("La demo requiere una base sin usuarios; no se modificaron datos")
    ids = {
        role: create_user(f"demo.{role}", password, role)
        for role in ("solicitante", "tecnico", "coordinador")
    }
    requester = {"id": ids["solicitante"], "role": "solicitante"}
    coordinator = {"id": ids["coordinador"], "role": "coordinador"}
    examples = [
        ("Sin acceso a la VPN", "El equipo de pruebas no logra conectarse a la VPN.", "alta"),
        (
            "Impresora sin conexión",
            "La impresora de demostración muestra estado desconectado.",
            "media",
        ),
        (
            "Error al iniciar sesión",
            "La cuenta sintética muestra un mensaje de acceso denegado.",
            "critica",
        ),
        (
            "Actualización de software",
            "Se solicita revisar la versión del editor en el equipo demo.",
            "baja",
        ),
    ]
    for title, description, priority in examples:
        ticket = create_ticket(
            requester, {"asunto": title, "descripcion": description, "prioridad": priority}
        )
        if priority == "alta":
            ticket = update_ticket(coordinator, ticket["id"], "asignacion", ids["tecnico"], 1)
            update_ticket(coordinator, ticket["id"], "estado", "en_progreso", ticket["version"])


if __name__ == "__main__":
    main()
