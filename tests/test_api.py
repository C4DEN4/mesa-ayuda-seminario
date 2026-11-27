"""Aceptación funcional de tickets y ciclo de vida por API."""

import pytest

from mesa_ayuda.db import get_db


def patch(client, csrf, ticket, action, value, version=None):
    return client.patch(f"/api/tickets/{ticket['id']}/{action}", headers=csrf(client), json={
        "valor": value, "version": ticket["version"] if version is None else version
    })


def test_registrar_incidente_y_evento_atomico(login, csrf):
    client = login()
    response = client.post("/api/tickets", headers=csrf(client), json={
        "asunto": "  Sin red  ", "descripcion": "  El equipo no tiene conexión  "
    })
    assert response.status_code == 201
    ticket = response.json
    assert ticket["asunto"] == "Sin red"
    assert ticket["estado"] == "abierto"
    assert ticket["version"] == 1
    assert ticket["tecnico_id"] is None
    history = client.get(f"/api/tickets/{ticket['id']}/historial").json["items"]
    assert len(history) == 1
    assert history[0]["accion"] == "creado"


def test_incidente_invalido_no_persiste(login, csrf, app):
    client = login()
    response = client.post("/api/tickets", headers=csrf(client), json={
        "asunto": "", "descripcion": "El equipo no tiene conexión"
    })
    assert response.status_code == 400
    with app.app_context():
        assert get_db().execute("SELECT count(*) FROM tickets").fetchone()[0] == 0
        assert get_db().execute("SELECT count(*) FROM events").fetchone()[0] == 0


def test_solicitante_solo_lista_y_ve_sus_incidentes(login, ticket):
    other = login("solicitante.dos")
    assert other.get("/api/tickets").json["items"] == []
    assert other.get(f"/api/tickets/{ticket['id']}").status_code == 404
    assert other.get(f"/api/tickets/{ticket['id']}/historial").status_code == 404
    coordinator = login("coordinador")
    assert len(coordinator.get("/api/tickets").json["items"]) == 1


def test_filtrar_por_estado_prioridad_y_asunto(login, csrf, ticket):
    client = login()
    client.post("/api/tickets", headers=csrf(client), json={
        "asunto": "Impresora", "descripcion": "La impresora está desconectada", "prioridad": "baja"
    })
    matches = client.get("/api/tickets?estado=abierto&prioridad=alta&q=VPN").json["items"]
    assert [row["id"] for row in matches] == [ticket["id"]]
    assert client.get("/api/tickets?estado=cerrado").json["items"] == []


def test_paginacion_estable_sin_duplicados(login, csrf):
    client = login()
    for number in range(26):
        response = client.post("/api/tickets", headers=csrf(client), json={
            "asunto": f"Incidente {number:02d}", "descripcion": "Descripción sintética de pruebas"
        })
        assert response.status_code == 201
    first = client.get("/api/tickets?page=1").json["items"]
    second = client.get("/api/tickets?page=2").json["items"]
    assert len(first) == 25 and len(second) == 1
    assert not ({row["id"] for row in first} & {row["id"] for row in second})
    assert first[0]["id"] > first[-1]["id"] > second[0]["id"]


@pytest.mark.parametrize("query", ["estado=inventado", "prioridad=urgente", "page=0", "page=x"])
def test_filtros_invalidos_generan_400(login, query):
    assert login().get(f"/api/tickets?{query}").status_code == 400


def test_flujo_completo_con_trazabilidad_y_cierre(login, csrf, ticket, ids):
    coordinator = login("coordinador")
    technician = login("tecnico.uno")
    response = patch(coordinator, csrf, ticket, "asignacion", ids["tecnico.uno"])
    assert response.status_code == 200
    current = response.json
    response = patch(technician, csrf, current, "estado", "en_progreso")
    assert response.status_code == 200
    current = response.json
    resolution = "Se restauró la configuración de VPN de pruebas"
    response = patch(technician, csrf, current, "resolucion", resolution)
    assert response.status_code == 200
    current = response.json
    assert current["estado"] == "resuelto" and current["resolucion"] == resolution
    response = patch(coordinator, csrf, current, "estado", "cerrado")
    assert response.status_code == 200
    current = response.json
    assert current["estado"] == "cerrado" and current["version"] == 5
    history = coordinator.get(f"/api/tickets/{ticket['id']}/historial").json["items"]
    assert [event["accion"] for event in history] == [
        "creado", "asignacion", "estado", "resolucion", "estado"
    ]
    assert patch(coordinator, csrf, current, "prioridad", "baja").status_code == 409


def test_actualizacion_obsoleta_no_pisa_cambios_ni_crea_eventos(login, csrf, ticket):
    client = login("coordinador")
    assert patch(client, csrf, ticket, "prioridad", "critica").status_code == 200
    assert patch(client, csrf, ticket, "prioridad", "baja").status_code == 409
    current = client.get(f"/api/tickets/{ticket['id']}").json
    assert current["prioridad"] == "critica" and current["version"] == 2
    assert len(client.get(f"/api/tickets/{ticket['id']}/historial").json["items"]) == 2


def test_no_inicia_sin_tecnico_ni_salta_a_cerrado(login, csrf, ticket):
    client = login("coordinador")
    assert patch(client, csrf, ticket, "estado", "en_progreso").status_code == 409
    assert patch(client, csrf, ticket, "estado", "cerrado").status_code == 409


@pytest.mark.parametrize("value", [9999, True, "3", None])
def test_asignacion_rechaza_tecnico_invalido(login, csrf, ticket, value):
    assert patch(login("coordinador"), csrf, ticket, "asignacion", value).status_code == 400


def test_no_puede_asignar_solicitante_como_tecnico(login, csrf, ticket, ids):
    client = login("coordinador")
    assert patch(client, csrf, ticket, "asignacion", ids["solicitante.dos"]).status_code == 400


def test_resolucion_exige_estado_en_progreso_y_texto_suficiente(login, csrf, ticket, ids):
    client = login("coordinador")
    assert patch(client, csrf, ticket, "resolucion", "Se revisó la VPN").status_code == 409
    current = patch(client, csrf, ticket, "asignacion", ids["tecnico.uno"]).json
    current = patch(client, csrf, current, "estado", "en_progreso").json
    assert patch(client, csrf, current, "resolucion", "ok").status_code == 400
    assert patch(client, csrf, current, "estado", "resuelto").status_code == 409


def test_tecnico_asignado_resuelve_pero_solo_coordinador_cierra(login, csrf, ticket, ids):
    coordinator = login("coordinador")
    technician = login("tecnico.uno")
    current = patch(coordinator, csrf, ticket, "asignacion", ids["tecnico.uno"]).json
    current = patch(technician, csrf, current, "estado", "en_progreso").json
    resolution = "Se reparó la conexión de pruebas"
    current = patch(technician, csrf, current, "resolucion", resolution).json
    assert patch(technician, csrf, current, "estado", "cerrado").status_code == 403
    assert patch(coordinator, csrf, current, "asignacion", ids["tecnico.dos"]).status_code == 409
    assert technician.get(f"/api/tickets/{ticket['id']}").json["estado"] == "resuelto"


@pytest.mark.parametrize("version", [None, 0, -1, True, "1"])
def test_version_invalida_rechazada(login, csrf, ticket, version):
    client = login("coordinador")
    response = client.patch(f"/api/tickets/{ticket['id']}/prioridad", headers=csrf(client),
                            json={"valor": "alta", "version": version})
    assert response.status_code == 400


def test_cuerpo_json_debe_ser_objeto(login, csrf):
    client = login()
    assert client.post("/api/tickets", headers=csrf(client), json=[]).status_code == 400
    assert client.post("/api/tickets", headers=csrf(client), data="no JSON").status_code == 415


def test_recurso_inexistente_y_accion_desconocida(login, csrf, ticket):
    client = login("coordinador")
    assert client.get("/api/tickets/99999").status_code == 404
    assert patch(client, csrf, ticket, "borrar", "x").status_code == 400


def test_pagina_fuera_de_rango_sqlite_se_rechaza(login):
    assert login().get("/api/tickets?page=999999999999999999999999999999").status_code == 400
