"""Aplicación Flask con sesión firmada, CSRF y vistas escapadas."""

import os
import secrets
import sqlite3
import time
from datetime import timedelta
from functools import wraps
from pathlib import Path

from flask import (
    Flask,
    abort,
    g,
    jsonify,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.exceptions import HTTPException, SecurityError
from werkzeug.security import check_password_hash, generate_password_hash

from . import service
from .db import close_db, get_db, init_db
from .domain import PRIORIDADES


def create_app(config=None) -> Flask:
    """Construye la aplicación; config permite aislar pruebas. No crea usuarios automáticamente."""
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        DATABASE=str(Path(app.instance_path) / "mesa_ayuda.sqlite"),
        SECRET_KEY=os.environ.get("MESA_SECRET_KEY"),
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=os.environ.get("MESA_HTTPS") == "1",
        PERMANENT_SESSION_LIFETIME=timedelta(minutes=30),
        MAX_CONTENT_LENGTH=16 * 1024,
        TRUSTED_HOSTS=["localhost", "127.0.0.1"],
    )
    if config:
        app.config.update(config)
    if not app.config["SECRET_KEY"]:
        # Clave local persistente, creada una sola vez fuera del repositorio.
        key_path = Path(app.instance_path) / "session.key"
        key_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            fd = os.open(key_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        except FileExistsError:
            pass
        else:
            with os.fdopen(fd, "w", encoding="utf-8") as stream:
                stream.write(secrets.token_hex(32))
        app.config["SECRET_KEY"] = key_path.read_text(encoding="utf-8")
    app.teardown_appcontext(close_db)
    dummy_hash = generate_password_hash(secrets.token_hex(24), method="scrypt")

    def is_api():
        return request.path.startswith("/api/")

    def authenticated(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            if g.user is None:
                if is_api():
                    abort(401, description="Inicie sesión")
                return redirect(url_for("login"))
            return view(*args, **kwargs)

        return wrapped

    @app.before_request
    def load_user():
        g.user = None
        if session.get("user_id") is not None:
            g.user = (
                get_db()
                .execute("SELECT id,username,role FROM users WHERE id=?", (session["user_id"],))
                .fetchone()
            )
        if "csrf" not in session:
            session["csrf"] = secrets.token_urlsafe(32)
        if request.method in ("POST", "PUT", "PATCH", "DELETE"):
            token = request.headers.get("X-CSRF-Token") or request.form.get("csrf", "")
            if not secrets.compare_digest(
                str(token).encode("utf-8"), session["csrf"].encode("utf-8")
            ):
                abort(400, description="Token CSRF inválido; recargue la página")

    @app.after_request
    def security_headers(response):
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; style-src 'self'; img-src 'self' data:; "
            "script-src 'none'; object-src 'none'; frame-ancestors 'none'; base-uri 'self'; "
            "form-action 'self'"
        )
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "same-origin"
        response.headers["Cache-Control"] = "no-store"
        if request.is_secure:
            response.headers["Strict-Transport-Security"] = "max-age=31536000"
        return response

    @app.context_processor
    def template_data():
        return {"csrf": session.get("csrf", ""), "prioridades": PRIORIDADES}

    @app.errorhandler(Exception)
    def errors(error):
        if isinstance(error, SecurityError):
            return "Host no permitido", 400, {"Content-Type": "text/plain; charset=utf-8"}
        if isinstance(error, service.DomainError):
            status, message = error.status, str(error)
        elif isinstance(error, ValueError):
            status, message = 400, str(error)
        elif isinstance(error, HTTPException):
            status, message = error.code, error.description
        elif isinstance(error, sqlite3.OperationalError):
            status, message = 503, "Base de datos no disponible. Compruebe la inicialización"
        else:
            app.logger.exception("Error no controlado")
            status, message = 500, "Error interno; contacte con el responsable"
        if is_api():
            return jsonify(error=message), status
        return render_template("error.html", message=message, status=status), status

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "GET":
            return render_template("login.html")
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        if len(username) > 40 or len(password) > 128:
            abort(400, description="Credenciales inválidas")
        db, now = get_db(), time.time()
        origin = request.remote_addr or "local"
        with db:
            db.execute("DELETE FROM login_attempts WHERE attempted_at < ?", (now - 60,))
            attempts = db.execute(
                "SELECT count(*) FROM login_attempts WHERE origin=?", (origin,)
            ).fetchone()[0]
            if attempts >= 5:
                abort(429, description="Espere un minuto antes de volver a intentar")
            db.execute("INSERT INTO login_attempts VALUES (?,?)", (origin, now))
        user = db.execute("SELECT * FROM users WHERE username=?", (username,)).fetchone()
        valid = check_password_hash(user["password_hash"] if user else dummy_hash, password)
        if not user or not valid:
            return render_template("login.html", error="Alias o contraseña incorrectos"), 401
        session.clear()
        session.update(user_id=user["id"], csrf=secrets.token_urlsafe(32))
        session.permanent = True
        return redirect(url_for("index"))

    @app.post("/logout")
    @authenticated
    def logout():
        session.clear()
        return redirect(url_for("login"))

    @app.get("/health")
    def health():
        get_db().execute("SELECT count(*) FROM tickets").fetchone()
        return jsonify(status="ok")

    @app.get("/")
    @authenticated
    def index():
        estado, prioridad, q, page = filters()
        tickets = service.list_tickets(g.user, estado, prioridad, q, page)
        return render_template(
            "index.html", tickets=tickets, estado=estado, prioridad=prioridad, q=q, page=page
        )

    def filters():
        return (
            request.args.get("estado", ""),
            request.args.get("prioridad", ""),
            request.args.get("q", ""),
            int(request.args.get("page", 1)),
        )

    @app.route("/tickets/nuevo", methods=["GET", "POST"])
    @authenticated
    def new_ticket():
        service.require_role(g.user, "solicitante", "coordinador")
        if request.method == "GET":
            return render_template("new.html")
        ticket = service.create_ticket(g.user, request.form)
        return redirect(url_for("detail", ticket_id=ticket["id"]))

    @app.get("/tickets/<int:ticket_id>")
    @authenticated
    def detail(ticket_id):
        ticket = service.get_ticket(g.user, ticket_id)
        technicians = (
            get_db()
            .execute("SELECT id,username FROM users WHERE role='tecnico' ORDER BY username")
            .fetchall()
        )
        return render_template(
            "detail.html",
            ticket=ticket,
            events=service.history(g.user, ticket_id),
            technicians=technicians,
        )

    @app.post("/tickets/<int:ticket_id>/actualizar")
    @authenticated
    def update_web(ticket_id):
        action, value = request.form.get("accion"), request.form.get("valor")
        if action == "asignacion":
            value = int(value or "")
        service.update_ticket(g.user, ticket_id, action, value, int(request.form.get("version", 0)))
        return redirect(url_for("detail", ticket_id=ticket_id))

    @app.get("/api/session")
    @authenticated
    def api_session():
        return jsonify(user=dict(g.user), csrf_token=session["csrf"])

    @app.route("/api/tickets", methods=["GET", "POST"])
    @authenticated
    def api_tickets():
        if request.method == "GET":
            return jsonify(items=service.list_tickets(g.user, *filters()), page=filters()[3])
        data = json_object()
        ticket = service.create_ticket(g.user, data)
        return jsonify(ticket), 201

    @app.get("/api/tickets/<int:ticket_id>")
    @authenticated
    def api_detail(ticket_id):
        return jsonify(service.get_ticket(g.user, ticket_id))

    @app.get("/api/tickets/<int:ticket_id>/historial")
    @authenticated
    def api_history(ticket_id):
        return jsonify(items=service.history(g.user, ticket_id))

    @app.patch("/api/tickets/<int:ticket_id>/<action>")
    @authenticated
    def api_update(ticket_id, action):
        data = json_object()
        return jsonify(
            service.update_ticket(g.user, ticket_id, action, data.get("valor"), data.get("version"))
        )

    def json_object():
        data = request.get_json()
        if not isinstance(data, dict):
            raise ValueError("El cuerpo JSON debe ser un objeto")
        return data

    with app.app_context():
        init_db()
    return app
