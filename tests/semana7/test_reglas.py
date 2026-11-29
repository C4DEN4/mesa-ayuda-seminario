"""Oráculos de R1, R2 y R3 derivados del contrato, sin consultar implementación.

Cada fila parametrizada tiene un ID formal y un comentario con su partición o decisión.
Las longitudes se miden después de strip; los resultados esperados no usan producción.
"""

import pytest

from mesa_ayuda.domain import _texto, validar_incidente
from mesa_ayuda.service import DomainError, require_role

pytestmark = pytest.mark.unitario


def test_r1_normaliza_y_prioridad_predeterminada(datos_sinteticos):
    """S7-R1-NORMALIZA: conserva Unicode, apóstrofo y espacios interiores."""
    asunto = datos_sinteticos["asunto"]
    descripcion = datos_sinteticos["descripcion"]
    resultado = validar_incidente(f" \t{asunto}\n", f"\n{descripcion}\t ")
    assert type(resultado) is dict
    assert resultado == {"asunto": asunto, "descripcion": descripcion, "prioridad": "media"}


@pytest.mark.parametrize(
    "longitud,aceptado",
    [
        pytest.param(2, False, id="S7-R1-ASUNTO-002"),  # Debajo del mínimo: rechazar.
        pytest.param(3, True, id="S7-R1-ASUNTO-003"),  # Mínimo inclusivo: aceptar.
        pytest.param(4, True, id="S7-R1-ASUNTO-004"),  # Vecino interior del mínimo: aceptar.
        pytest.param(119, True, id="S7-R1-ASUNTO-119"),  # Vecino interior del máximo: aceptar.
        pytest.param(120, True, id="S7-R1-ASUNTO-120"),  # Máximo inclusivo: aceptar.
        pytest.param(121, False, id="S7-R1-ASUNTO-121"),  # Encima del máximo: rechazar.
    ],
)
def test_r1_limites_asunto(datos_sinteticos, longitud, aceptado):
    asunto = datos_sinteticos["asuntos"][longitud]
    descripcion = datos_sinteticos["descripcion"]
    if aceptado:
        resultado = validar_incidente(f" {asunto} ", descripcion, "alta")
        assert type(resultado) is dict
        assert resultado == {"asunto": asunto, "descripcion": descripcion, "prioridad": "alta"}
    else:
        with pytest.raises(ValueError) as error:
            validar_incidente(f" {asunto} ", descripcion, "alta")
        assert type(error.value) is ValueError


@pytest.mark.parametrize(
    "longitud,aceptado",
    [
        pytest.param(9, False, id="S7-R1-DESCRIPCION-0009"),  # Debajo del mínimo: rechazar.
        pytest.param(10, True, id="S7-R1-DESCRIPCION-0010"),  # Mínimo inclusivo: aceptar.
        pytest.param(11, True, id="S7-R1-DESCRIPCION-0011"),  # Vecino del mínimo: aceptar.
        pytest.param(1999, True, id="S7-R1-DESCRIPCION-1999"),  # Vecino del máximo: aceptar.
        pytest.param(2000, True, id="S7-R1-DESCRIPCION-2000"),  # Máximo inclusivo: aceptar.
        pytest.param(2001, False, id="S7-R1-DESCRIPCION-2001"),  # Encima del máximo: rechazar.
    ],
)
def test_r1_limites_descripcion(datos_sinteticos, longitud, aceptado):
    asunto = datos_sinteticos["asunto"]
    descripcion = datos_sinteticos["descripciones"][longitud]
    if aceptado:
        resultado = validar_incidente(asunto, f"\t{descripcion}\n", "baja")
        assert type(resultado) is dict
        assert resultado == {"asunto": asunto, "descripcion": descripcion, "prioridad": "baja"}
    else:
        with pytest.raises(ValueError) as error:
            validar_incidente(asunto, f"\t{descripcion}\n", "baja")
        assert type(error.value) is ValueError


@pytest.mark.parametrize(
    "prioridad",
    [
        pytest.param("baja", id="S7-R1-PRIORIDAD-BAJA"),  # Miembro válido del catálogo.
        pytest.param("media", id="S7-R1-PRIORIDAD-MEDIA"),  # Miembro válido del catálogo.
        pytest.param("alta", id="S7-R1-PRIORIDAD-ALTA"),  # Miembro válido del catálogo.
        pytest.param("critica", id="S7-R1-PRIORIDAD-CRITICA"),  # Miembro sin tilde válido.
    ],
)
def test_r1_catalogo_prioridades(datos_sinteticos, prioridad):
    asunto = datos_sinteticos["asunto"]
    descripcion = datos_sinteticos["descripcion"]
    resultado = validar_incidente(asunto, descripcion, prioridad)
    assert type(resultado) is dict
    assert resultado == {"asunto": asunto, "descripcion": descripcion, "prioridad": prioridad}


@pytest.mark.parametrize(
    "prioridad",
    [
        pytest.param("urgente", id="S7-R1-PRIORIDAD-AJENA"),  # Valor ajeno al catálogo.
        pytest.param("Alta", id="S7-R1-PRIORIDAD-MAYUSCULA"),  # Mayúscula no autorizada.
        pytest.param("crítica", id="S7-R1-PRIORIDAD-TILDE"),  # La tilde cambia el valor.
        pytest.param(" alta ", id="S7-R1-PRIORIDAD-ESPACIOS"),  # No se normaliza prioridad.
        pytest.param("", id="S7-R1-PRIORIDAD-VACIA"),  # Cadena vacía fuera del catálogo.
        pytest.param(" \t\n", id="S7-R1-PRIORIDAD-BLANCOS"),  # Solo blancos no autorizados.
    ],
)
def test_r1_prioridades_invalidas(datos_sinteticos, prioridad):
    with pytest.raises(ValueError) as error:
        validar_incidente(datos_sinteticos["asunto"], datos_sinteticos["descripcion"], prioridad)
    assert type(error.value) is ValueError


@pytest.mark.parametrize(
    "campo,valor",
    [
        pytest.param("asunto", None, id="S7-R1-ASUNTO-NONE"),  # Ausencia en lugar de str.
        pytest.param("asunto", 731, id="S7-R1-ASUNTO-NUMERO"),  # Entero en lugar de str.
        pytest.param("asunto", True, id="S7-R1-ASUNTO-BOOL"),  # Booleano en lugar de str.
        pytest.param("asunto", ["ñ"], id="S7-R1-ASUNTO-LISTA"),  # Lista en lugar de str.
        pytest.param("descripcion", None, id="S7-R1-DESCRIPCION-NONE"),  # Ausencia inválida.
        pytest.param("descripcion", 731, id="S7-R1-DESCRIPCION-NUMERO"),  # Entero inválido.
        pytest.param("descripcion", False, id="S7-R1-DESCRIPCION-BOOL"),  # Booleano inválido.
        pytest.param("descripcion", ["ñ"], id="S7-R1-DESCRIPCION-LISTA"),  # Lista inválida.
        pytest.param("prioridad", None, id="S7-R1-PRIORIDAD-NONE"),  # Ausencia inválida.
        pytest.param("prioridad", 731, id="S7-R1-PRIORIDAD-NUMERO"),  # Entero inválido.
        pytest.param("prioridad", True, id="S7-R1-PRIORIDAD-BOOL"),  # Booleano inválido.
        pytest.param("prioridad", ["alta"], id="S7-R1-PRIORIDAD-LISTA"),  # Lista inválida.
    ],
)
def test_r1_tipos_invalidos(datos_sinteticos, campo, valor):
    entrada = {
        "asunto": datos_sinteticos["asunto"],
        "descripcion": datos_sinteticos["descripcion"],
        "prioridad": "critica",
    }
    entrada[campo] = valor
    with pytest.raises(ValueError) as error:
        validar_incidente(**entrada)
    assert type(error.value) is ValueError


@pytest.mark.parametrize(
    "campo,valor",
    [
        pytest.param("asunto", "", id="S7-R1-ASUNTO-VACIO"),  # Asunto vacío inválido.
        pytest.param("asunto", " \t\n", id="S7-R1-ASUNTO-BLANCOS"),  # Vacío tras strip.
        pytest.param("descripcion", "", id="S7-R1-DESCRIPCION-VACIA"),  # Descripción vacía.
        pytest.param("descripcion", " \t\n", id="S7-R1-DESCRIPCION-BLANCOS"),  # Tras strip.
    ],
)
def test_r1_textos_vacios(datos_sinteticos, campo, valor):
    entrada = {
        "asunto": datos_sinteticos["asunto"],
        "descripcion": datos_sinteticos["descripcion"],
        "prioridad": "alta",
    }
    entrada[campo] = valor
    with pytest.raises(ValueError) as error:
        validar_incidente(**entrada)
    assert type(error.value) is ValueError


@pytest.mark.parametrize(
    "asunto_valido,descripcion_valida,prioridad_valida,aceptado",
    [
        pytest.param(True, True, True, True, id="S7-R1-DECISION-VVV"),  # V/V/V acepta.
        pytest.param(True, True, False, False, id="S7-R1-DECISION-VVI"),  # V/V/I rechaza.
        pytest.param(True, False, True, False, id="S7-R1-DECISION-VIV"),  # V/I/V rechaza.
        pytest.param(True, False, False, False, id="S7-R1-DECISION-VII"),  # V/I/I rechaza.
        pytest.param(False, True, True, False, id="S7-R1-DECISION-IVV"),  # I/V/V rechaza.
        pytest.param(False, True, False, False, id="S7-R1-DECISION-IVI"),  # I/V/I rechaza.
        pytest.param(False, False, True, False, id="S7-R1-DECISION-IIV"),  # I/I/V rechaza.
        pytest.param(False, False, False, False, id="S7-R1-DECISION-III"),  # I/I/I rechaza.
    ],
)
def test_r1_tabla_decision(
    datos_sinteticos, asunto_valido, descripcion_valida, prioridad_valida, aceptado
):
    asunto = datos_sinteticos["asunto"] if asunto_valido else "ñ"
    descripcion = datos_sinteticos["descripcion"] if descripcion_valida else "corto ñ"
    prioridad = "critica" if prioridad_valida else "sin_catalogo"
    if aceptado:
        resultado = validar_incidente(asunto, descripcion, prioridad)
        assert type(resultado) is dict
        assert resultado == {
            "asunto": datos_sinteticos["asunto"],
            "descripcion": datos_sinteticos["descripcion"],
            "prioridad": "critica",
        }
    else:
        with pytest.raises(ValueError) as error:
            validar_incidente(asunto, descripcion, prioridad)
        assert type(error.value) is ValueError


@pytest.mark.parametrize(
    "longitud,aceptado",
    [
        pytest.param(9, False, id="S7-R2-RESOLUCION-0009"),  # Debajo del mínimo: rechazar.
        pytest.param(10, True, id="S7-R2-RESOLUCION-0010"),  # Mínimo inclusivo: aceptar.
        pytest.param(11, True, id="S7-R2-RESOLUCION-0011"),  # Vecino del mínimo: aceptar.
        pytest.param(1999, True, id="S7-R2-RESOLUCION-1999"),  # Vecino del máximo: aceptar.
        pytest.param(2000, True, id="S7-R2-RESOLUCION-2000"),  # Máximo inclusivo: aceptar.
        pytest.param(2001, False, id="S7-R2-RESOLUCION-2001"),  # Encima del máximo: rechazar.
    ],
)
def test_r2_limites_resolucion(datos_sinteticos, longitud, aceptado):
    resolucion = datos_sinteticos["resoluciones"][longitud]
    if aceptado:
        resultado = _texto(f"\t{resolucion}\n", "La resolución", 10, 2000)
        assert type(resultado) is str
        assert resultado == resolucion
    else:
        with pytest.raises(ValueError) as error:
            _texto(f"\t{resolucion}\n", "La resolución", 10, 2000)
        assert type(error.value) is ValueError


def test_r2_normaliza_espacios_y_conserva_texto(datos_sinteticos):
    """S7-R2-NORMALIZA: strip exacto sin alterar tildes, ñ, apóstrofo ni texto interior."""
    resolucion = datos_sinteticos["resolucion"]
    resultado = _texto(f" \t\n{resolucion}\r\n ", "La resolución", 10, 2000)
    assert type(resultado) is str
    assert resultado == resolucion


@pytest.mark.parametrize(
    "valor",
    [
        pytest.param(None, id="S7-R2-RESOLUCION-NONE"),  # Ausencia en lugar de str.
        pytest.param(731, id="S7-R2-RESOLUCION-NUMERO"),  # Entero en lugar de str.
        pytest.param(True, id="S7-R2-RESOLUCION-BOOL"),  # Booleano en lugar de str.
        pytest.param(["señal"], id="S7-R2-RESOLUCION-LISTA"),  # Lista en lugar de str.
        pytest.param("", id="S7-R2-RESOLUCION-VACIA"),  # Cadena vacía bajo el mínimo.
        pytest.param(" \t\n", id="S7-R2-RESOLUCION-BLANCOS"),  # Cadena vacía tras strip.
    ],
)
def test_r2_resoluciones_invalidas(valor):
    with pytest.raises(ValueError) as error:
        _texto(valor, "La resolución", 10, 2000)
    assert type(error.value) is ValueError


@pytest.mark.parametrize(
    "rol,permitido",
    [
        pytest.param("solicitante", False, id="S7-R3-PRI-SOLICITANTE"),  # No puede priorizar.
        pytest.param("tecnico", False, id="S7-R3-PRI-TECNICO"),  # No puede priorizar.
        pytest.param("coordinador", True, id="S7-R3-PRI-COORDINADOR"),  # Puede priorizar.
    ],
)
def test_r3_roles_para_cambiar_prioridad(datos_sinteticos, rol, permitido):
    actor = datos_sinteticos["actores"][rol]
    if permitido:
        assert require_role(actor, "coordinador") is None
    else:
        with pytest.raises(DomainError) as error:
            require_role(actor, "coordinador")
        assert type(error.value) is DomainError
        assert error.value.status == 403


@pytest.mark.parametrize(
    "rol,permitido",
    [
        pytest.param("solicitante", False, id="S7-R3-ATE-SOLICITANTE"),  # Fuera de ambos roles.
        pytest.param("tecnico", True, id="S7-R3-ATE-TECNICO"),  # Primer rol autorizado.
        pytest.param("coordinador", True, id="S7-R3-ATE-COORDINADOR"),  # Segundo autorizado.
    ],
)
def test_r3_roles_para_atender(datos_sinteticos, rol, permitido):
    actor = datos_sinteticos["actores"][rol]
    if permitido:
        assert require_role(actor, "tecnico", "coordinador") is None
    else:
        with pytest.raises(DomainError) as error:
            require_role(actor, "tecnico", "coordinador")
        assert type(error.value) is DomainError
        assert error.value.status == 403


@pytest.mark.parametrize(
    "rol",
    [
        pytest.param("solicitante", id="S7-R3-SIN-ROLES-SOLICITANTE"),  # Sin roles, denegar.
        pytest.param("tecnico", id="S7-R3-SIN-ROLES-TECNICO"),  # Sin roles, denegar.
        pytest.param("coordinador", id="S7-R3-SIN-ROLES-COORDINADOR"),  # Sin roles, denegar.
    ],
)
def test_r3_sin_roles_autorizados(datos_sinteticos, rol):
    with pytest.raises(DomainError) as error:
        require_role(datos_sinteticos["actores"][rol], *())
    assert type(error.value) is DomainError
    assert error.value.status == 403
