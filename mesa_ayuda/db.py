"""Persistencia SQLite con parámetros, restricciones y transacciones."""

import sqlite3
from pathlib import Path

from flask import current_app, g
from werkzeug.security import generate_password_hash

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
 id INTEGER PRIMARY KEY, username TEXT NOT NULL UNIQUE,
 password_hash TEXT NOT NULL,
 role TEXT NOT NULL CHECK(role IN ('solicitante','tecnico','coordinador'))
);
CREATE TABLE IF NOT EXISTS tickets (
 id INTEGER PRIMARY KEY, asunto TEXT NOT NULL, descripcion TEXT NOT NULL,
 prioridad TEXT NOT NULL CHECK(prioridad IN ('baja','media','alta','critica')),
 estado TEXT NOT NULL DEFAULT 'abierto'
   CHECK(estado IN ('abierto','en_progreso','resuelto','cerrado')),
 solicitante_id INTEGER NOT NULL REFERENCES users(id),
 tecnico_id INTEGER REFERENCES users(id), resolucion TEXT NOT NULL DEFAULT '',
 created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ','now')),
 updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ','now')),
 version INTEGER NOT NULL DEFAULT 1
);
CREATE INDEX IF NOT EXISTS idx_tickets_owner ON tickets(solicitante_id, id);
CREATE INDEX IF NOT EXISTS idx_tickets_status ON tickets(estado, id);
CREATE TABLE IF NOT EXISTS events (
 id INTEGER PRIMARY KEY, ticket_id INTEGER NOT NULL REFERENCES tickets(id),
 actor_id INTEGER NOT NULL REFERENCES users(id), accion TEXT NOT NULL,
 detalle TEXT NOT NULL,
 created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ','now'))
);
CREATE INDEX IF NOT EXISTS idx_events_ticket ON events(ticket_id, id);
CREATE TABLE IF NOT EXISTS login_attempts (
 origin TEXT NOT NULL, attempted_at REAL NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_login_origin ON login_attempts(origin, attempted_at);
"""


def get_db() -> sqlite3.Connection:
    """Devuelve la conexión de la petición con FK activas; propaga errores SQLite."""
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"], timeout=10)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(_error=None) -> None:
    """Cierra la conexión al terminar la petición o el contexto."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db() -> None:
    """Crea el esquema sin borrar datos; devuelve None o propaga errores de disco."""
    Path(current_app.config["DATABASE"]).parent.mkdir(parents=True, exist_ok=True)
    get_db().executescript(SCHEMA)


def create_user(username: str, password: str, role: str) -> int:
    """Crea una cuenta con scrypt; devuelve ID o lanza ValueError/IntegrityError."""
    if not isinstance(username, str) or not 3 <= len(username.strip()) <= 40:
        raise ValueError("El alias debe tener entre 3 y 40 caracteres")
    if not isinstance(password, str) or not 12 <= len(password) <= 128:
        raise ValueError("La contraseña debe tener entre 12 y 128 caracteres")
    if role not in ("solicitante", "tecnico", "coordinador"):
        raise ValueError("Rol inválido")
    db = get_db()
    with db:
        result = db.execute(
            "INSERT INTO users(username,password_hash,role) VALUES (?,?,?)",
            (username.strip(), generate_password_hash(password, method="scrypt"), role),
        )
    return result.lastrowid
