# Casos esperados (SPEC.md), solo nodos; el grafo se prueba después.
#
# clasifica(estado) -> {"tipo_consulta": ...}
#   1. "Hola, a cuanto equivale la pension?"      -> "precio"
#   2. "Hola, ¿permiten visita familiar al CAMPUS?" -> "otro"
#   3. "¿CUÁNTO ES LA PENSIÓN?"                    -> "precio"
#   4. "¿Cuánto cuesta la carrera?"                -> "precio"
#   5. "Qué precioso campus, ¿puedo visitarlo?"    -> "otro"
#   6. ""                                          -> "vacia"
#   7. "   "                                       -> "vacia"
#   8. "¡Quiero saber el costo!"                   -> "precio"
#
# Nodos de respuesta (no leen el estado, devuelven solo "mensaje"):
#   responde_precio -> {"mensaje": "Déjame revisar el catálogo según la escala"}
#   responde_otro   -> {"mensaje": "Lo reviso, un momento por favor"}
#   pide_consulta   -> {"mensaje": "Escríbame su consulta, por favor"}
#
# Inmutabilidad (criterio 7):
#   clasifica no modifica el diccionario que recibe; 'consulta' no cambia.

import pytest

from agente import clasifica, pide_consulta, responde_otro, responde_precio


@pytest.mark.parametrize(
    "consulta, esperado",
    [
        ("Hola, a cuanto equivale la pension?", "precio"),
        ("Hola, ¿permiten visita familiar al CAMPUS?", "otro"),
        ("¿CUÁNTO ES LA PENSIÓN?", "precio"),
        ("¿Cuánto cuesta la carrera?", "precio"),
        ("Qué precioso campus, ¿puedo visitarlo?", "otro"),
        ("", "vacia"),
        ("   ", "vacia"),
        ("¡Quiero saber el costo!", "precio"),
    ],
)
def test_clasifica(consulta, esperado):
    assert clasifica({"consulta": consulta}) == {"tipo_consulta": esperado}


def test_responde_precio():
    assert responde_precio({}) == {
        "mensaje": "Déjame revisar el catálogo según la escala"
    }


def test_responde_otro():
    assert responde_otro({}) == {"mensaje": "Lo reviso, un momento por favor"}


def test_pide_consulta():
    assert pide_consulta({}) == {"mensaje": "Escríbame su consulta, por favor"}


def test_clasifica_no_modifica_el_estado():
    estado = {"consulta": "¿Cuánto cuesta la carrera?"}
    copia = dict(estado)
    clasifica(estado)
    assert estado == copia
