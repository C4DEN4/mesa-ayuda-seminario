"""Contrato HU-01 escrito antes de la implementación y conservado durante el refactor."""

import pytest

from mesa_ayuda.domain import validar_incidente


def test_caso_normal_prioridad_predeterminada():
    assert validar_incidente("Sin red", "Equipo sin conexión") == {
        "asunto": "Sin red", "descripcion": "Equipo sin conexión", "prioridad": "media"
    }


def test_caso_normal_recorta_espacios():
    assert validar_incidente("  VPN  ", "  No conecta la VPN  ", "alta") == {
        "asunto": "VPN", "descripcion": "No conecta la VPN", "prioridad": "alta"
    }


def test_limites_minimos_inclusivos():
    assert validar_incidente("abc", "x" * 10, "baja")["asunto"] == "abc"


def test_limites_maximos_inclusivos():
    assert validar_incidente("a" * 120, "x" * 2000, "critica")["descripcion"] == "x" * 2000


@pytest.mark.parametrize("asunto,descripcion,prioridad", [
    ("", "x" * 10, "media"), ("ab", "x" * 10, "media"),
    ("a" * 121, "x" * 10, "media"), ("abc", "x" * 9, "media"),
    ("abc", "x" * 2001, "media"), ("abc", "x" * 10, "urgente"),
    (None, "x" * 10, "media"), ("abc", 123, "media"),
    ("abc", "x" * 10, ["alta"]), ("   ", "x" * 10, "media")
])
def test_rechaza_dato_invalido(asunto, descripcion, prioridad):
    with pytest.raises(ValueError):
        validar_incidente(asunto, descripcion, prioridad)
