"""Pruebas de abuso y controles de seguridad del prototipo."""

import secrets

import pytest
from werkzeug.security import check_password_hash

from mesa_ayuda.db import create_user, get_db


def test_api_exige_sesion_y_rol_procede_del_servidor(client, login):
    assert client.get("/api/tickets").status_code == 401
    actor = login()
    session = actor.get("/api/session").json
    assert session["user"]["role"] == "solicitante"
    assert "password_hash" not in session["user"]
    assert len(session["csrf_token"]) >= 32


def test_login_exige_csrf(client):
    assert client.post("/login", data={"username": "coordinador"}).status_code == 400


def test_api_mutacion_exige_csrf_y_no_crea_ticket(login):
    client = login()
    response = client.post("/api/tickets", json={
        "asunto": "Sin red", "descripcion": "No hay conexión en el equipo"
    })
    assert response.status_code == 400
    assert client.get("/api/tickets").json["items"] == []


def test_csrf_no_ascii_se_rechaza_con_error_controlado(login):
    client = login()
    assert client.post("/api/tickets", headers={"X-CSRF-Token": "ñ"}, json={}).status_code == 400


def test_solicitante_no_puede_alterar_prioridad_ni_asignacion(login, csrf, ticket, ids):
    client = login()
    for action, value in (("prioridad", "critica"), ("asignacion", ids["tecnico.uno"]),
                          ("estado", "en_progreso")):
        response = client.patch(f"/api/tickets/{ticket['id']}/{action}", headers=csrf(client),
                                json={"valor": value, "version": 1, "role": "coordinador"})
        assert response.status_code == 403
    assert client.get(f"/api/tickets/{ticket['id']}").json["version"] == 1


def test_tecnico_ajeno_no_cambia_ticket_ni_cierra(login, csrf, ticket, ids):
    coordinator = login("coordinador")
    response = coordinator.patch(f"/api/tickets/{ticket['id']}/asignacion",
                                 headers=csrf(coordinator),
                                 json={"valor": ids["tecnico.uno"], "version": 1})
    assert response.status_code == 200
    other = login("tecnico.dos")
    assert other.patch(f"/api/tickets/{ticket['id']}/estado", headers=csrf(other),
                       json={"valor": "en_progreso", "version": 2}).status_code == 403


def test_tecnico_no_crea_tickets(login, csrf):
    client = login("tecnico.uno")
    assert client.post("/api/tickets", headers=csrf(client), json={
        "asunto": "Sin red", "descripcion": "No hay conexión en el equipo"
    }).status_code == 403


def test_sql_injection_en_busqueda_se_trata_como_texto(login, ticket):
    client = login()
    assert client.get("/api/tickets", query_string={"q": "' OR 1=1 --"}).json["items"] == []
    assert len(client.get("/api/tickets").json["items"]) == 1


def test_sql_injection_en_login_no_autentica(client):
    with client.session_transaction() as session:
        session["csrf"] = secrets.token_urlsafe(32)
        token = session["csrf"]
    response = client.post("/login", data={
        "username": "' OR 1=1 --", "password": "cualquier-cadena", "csrf": token
    })
    assert response.status_code == 401
    assert client.get("/api/tickets").status_code == 401


def test_hash_scrypt_con_sal_distinta_y_no_se_guarda_password(app, sample_password):
    with app.app_context():
        hashes = [row[0] for row in get_db().execute("SELECT password_hash FROM users")]
        assert all(value.startswith("scrypt:") for value in hashes)
        assert len(hashes) == len(set(hashes))
        assert all(check_password_hash(value, sample_password) for value in hashes)
        assert sample_password not in str(hashes)


@pytest.mark.parametrize("username,password,role", [
    ("ab", "cadena-suficiente", "tecnico"),
    ("usuario", "corta", "solicitante"),
    ("usuario", "cadena-suficiente", "administrador"),
])
def test_creacion_usuario_valida_contrato(app, username, password, role):
    with app.app_context(), pytest.raises(ValueError):
        create_user(username, password, role)


def test_login_limita_intentos_por_origen(client):
    with client.session_transaction() as session:
        session["csrf"] = secrets.token_urlsafe(32)
        token = session["csrf"]
    for _ in range(5):
        assert client.post("/login", data={
            "username": "no-existe", "password": "incorrecta", "csrf": token
        }).status_code == 401
    assert client.post("/login", data={"csrf": token}).status_code == 429


def test_cabeceras_y_cookie_de_sesion(client, login):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "ok"}
    assert "frame-ancestors 'none'" in response.headers["Content-Security-Policy"]
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["Cache-Control"] == "no-store"
    assert "HttpOnly" in response.headers["Set-Cookie"]
    assert "SameSite=Lax" in response.headers["Set-Cookie"]
    client = login()
    assert client.get("/api/session").status_code == 200


def test_host_no_confiable_rechazado(client):
    assert client.get("/health", headers={"Host": "atacante.invalid"}).status_code == 400


def test_body_excesivo_rechazado(login, csrf):
    client = login()
    assert client.post("/api/tickets", headers=csrf(client), json={
        "asunto": "Sin red", "descripcion": "x" * 20000
    }).status_code == 413
