"""Datos ficticios compartidos por pruebas unitarias sin aplicación ni base de datos."""

import pytest


def pytest_configure(config):
    config.addinivalue_line(
        "markers", "unitario: evalúa una función pura sin crear aplicación ni base de datos"
    )


@pytest.fixture(scope="module")
def datos_sinteticos():
    """Alias, identificadores y textos inventados; no representan personas reales."""
    semilla = "Bogotá, señal débil del equipo 'NUBE-ñ' S7-731; "

    def texto(longitud):
        return (semilla * (longitud // len(semilla) + 1))[:longitud - 1] + "ñ"

    return {
        "asunto": "Bogotá: señal  ñ del equipo 'NUBE-731'",
        "descripcion": (
            "Caso ficticio S7-INC-731: la conexión de Bogotá falla en el equipo 'NUBE-ñ'."
        ),
        "resolucion": (
            "Se restauró la señal  en Bogotá del equipo ficticio 'NUBE-ñ'; caso S7-INC-731."
        ),
        "asuntos": {longitud: texto(longitud) for longitud in (2, 3, 4, 119, 120, 121)},
        "descripciones": {
            longitud: texto(longitud) for longitud in (9, 10, 11, 1999, 2000, 2001)
        },
        "resoluciones": {
            longitud: texto(longitud) for longitud in (9, 10, 11, 1999, 2000, 2001)
        },
        "actores": {
            "solicitante": {"id": 73101, "username": "s7.nube.nandú", "role": "solicitante"},
            "tecnico": {"id": 73102, "username": "s7.faro.ñ", "role": "tecnico"},
            "coordinador": {"id": 73103, "username": "s7.órbita", "role": "coordinador"},
        },
    }
