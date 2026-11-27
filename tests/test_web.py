"""Vistas accesibles y escape de datos introducidos por usuarios."""


def test_portada_redirige_a_login_y_formulario_disponible(client):
    response = client.get("/")
    assert response.status_code == 302 and response.location.endswith("/login")
    page = client.get("/login")
    assert page.status_code == 200
    assert b'csrf' in page.data


def test_solicitante_puede_crear_y_consultar_desde_formulario(login, csrf):
    client = login()
    assert client.get("/tickets/nuevo").status_code == 200
    response = client.post("/tickets/nuevo", headers=csrf(client), data={
        "asunto": "Falla de impresora", "descripcion": "La impresora de pruebas no responde",
        "prioridad": "media",
    })
    assert response.status_code == 302
    assert client.get(response.location).status_code == 200
    assert client.get("/").status_code == 200


def test_xss_escapado_en_lista_y_detalle(login, csrf):
    client = login()
    payload = "<script>alert(1)</script>"
    response = client.post("/api/tickets", headers=csrf(client), json={
        "asunto": payload, "descripcion": payload
    })
    assert response.status_code == 201
    for path in ("/", f"/tickets/{response.json['id']}"):
        page = client.get(path)
        assert page.status_code == 200
        assert payload.encode() not in page.data
        assert b"&lt;script&gt;" in page.data


def test_logout_invalida_sesion(login, csrf):
    client = login()
    assert client.post("/logout", headers=csrf(client)).status_code == 302
    assert client.get("/api/session").status_code == 401


def test_tecnico_no_accede_a_formulario_nuevo(login):
    assert login("tecnico.uno").get("/tickets/nuevo").status_code == 403


def test_formulario_asignacion_sin_valor_devuelve_400(login, csrf, ticket):
    client = login("coordinador")
    response = client.post(f"/tickets/{ticket['id']}/actualizar", headers=csrf(client), data={
        "accion": "asignacion", "version": 1
    })
    assert response.status_code == 400
