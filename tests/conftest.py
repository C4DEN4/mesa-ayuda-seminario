"""Entornos aislados y clientes autenticados mediante el login real."""

import secrets
import shutil

import pytest

from mesa_ayuda.app import create_app
from mesa_ayuda.db import create_user


@pytest.fixture(scope="session")
def sample_password():
    return secrets.token_urlsafe(24)


@pytest.fixture(scope="session")
def base_database(tmp_path_factory, sample_password):
    path = tmp_path_factory.mktemp("database") / "base.sqlite"
    app = create_app({"TESTING": True, "DATABASE": str(path), "SECRET_KEY": "test-only-key"})
    with app.app_context():
        ids = {name: create_user(name, sample_password, role) for name, role in (
            ("solicitante.uno", "solicitante"), ("solicitante.dos", "solicitante"),
            ("tecnico.uno", "tecnico"), ("tecnico.dos", "tecnico"),
            ("coordinador", "coordinador"),
        )}
    return path, ids


@pytest.fixture
def app(tmp_path, base_database):
    source, _ids = base_database
    path = tmp_path / "test.sqlite"
    shutil.copy2(source, path)
    return create_app({"TESTING": True, "DATABASE": str(path), "SECRET_KEY": "test-only-key"})


@pytest.fixture
def ids(base_database):
    return base_database[1]


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def login(app, sample_password):
    def authenticate(username="solicitante.uno"):
        client = app.test_client()
        with client.session_transaction() as session:
            session["csrf"] = secrets.token_urlsafe(32)
            token = session["csrf"]
        response = client.post("/login", data={
            "username": username, "password": sample_password, "csrf": token
        })
        assert response.status_code == 302
        return client
    return authenticate


@pytest.fixture
def csrf():
    def headers(client):
        with client.session_transaction() as session:
            return {"X-CSRF-Token": session["csrf"]}
    return headers


@pytest.fixture
def ticket(login, csrf):
    client = login()
    response = client.post("/api/tickets", headers=csrf(client), json={
        "asunto": "VPN sin conexión", "descripcion": "El equipo de pruebas no conecta a VPN",
        "prioridad": "alta",
    })
    assert response.status_code == 201
    return response.json
