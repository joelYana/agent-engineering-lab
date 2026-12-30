# Casos esperados (SPEC.md)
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
#   9. "???"                                       -> "vacia"
#
# Nodos de respuesta (no leen el estado, devuelven solo "mensaje"):
#   responde_precio -> {"mensaje": "Déjame revisar el catálogo según la escala"}
#   responde_otro   -> {"mensaje": "Lo reviso, un momento por favor"}
#   pide_consulta   -> {"mensaje": "Escríbame su consulta, por favor"}
#
# Inmutabilidad (criterio 7):
#   clasifica no modifica el diccionario que recibe; 'consulta' no cambia.
#
# elige_camino(estado) -> nombre del nodo siguiente, según tipo_consulta:
#   "precio" -> "responde_precio"
#   "otro"   -> "responde_otro"
#   "vacia"  -> "pide_consulta"
#
# Agente completo: arma_grafo().invoke({"consulta": ...}) devuelve exactamente
# {"consulta", "tipo_consulta", "mensaje"}, con los 9 casos de la tabla:
#   1. "Hola, a cuanto equivale la pension?"        -> precio, "Déjame revisar el catálogo según la escala"
#   2. "Hola, ¿permiten visita familiar al CAMPUS?" -> otro,   "Lo reviso, un momento por favor"
#   3. "¿CUÁNTO ES LA PENSIÓN?"                     -> precio, "Déjame revisar el catálogo según la escala"
#   4. "¿Cuánto cuesta la carrera?"                 -> precio, "Déjame revisar el catálogo según la escala"
#   5. "Qué precioso campus, ¿puedo visitarlo?"     -> otro,   "Lo reviso, un momento por favor"
#   6. ""                                           -> vacia,  "Escríbame su consulta, por favor"
#   7. "   "                                        -> vacia,  "Escríbame su consulta, por favor"
#   8. "¡Quiero saber el costo!"                    -> precio, "Déjame revisar el catálogo según la escala"
#   9. "???"                                        -> vacia, "Escríbame su consulta, por favor"

#
# Palabras de precio (criterio 1): clasifica({"consulta": "quiero saber " + palabra})
# devuelve {"tipo_consulta": "precio"} para cada una de las 8 palabras:
#   pension, pensión, mensualidad, precio, dinero, costo, precios, cuesta
#
# Signos (paso 2 de clasifica): clasifica({"consulta": signo + "precio" + signo})
# devuelve {"tipo_consulta": "precio"} para cada uno de los 10 signos:
#   ¿  ?  ¡  !  .  ,  :  ;  (  )
#
# Tipo inválido (criterio 8): elige_camino({"tipo_consulta": "preci"}) lanza ValueError.

import pytest

from agente import (
    arma_grafo,
    clasifica,
    elige_camino,
    pide_consulta,
    responde_otro,
    responde_precio,
)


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
        ("???", "vacia"),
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


@pytest.mark.parametrize(
    "tipo, nodo",
    [
        ("precio", "responde_precio"),
        ("otro", "responde_otro"),
        ("vacia", "pide_consulta"),
    ],
)
def test_elige_camino(tipo, nodo):
    assert elige_camino({"tipo_consulta": tipo}) == nodo


MSG_PRECIO = "Déjame revisar el catálogo según la escala"
MSG_OTRO = "Lo reviso, un momento por favor"
MSG_VACIA = "Escríbame su consulta, por favor"


@pytest.mark.parametrize(
    "consulta, tipo, mensaje",
    [
        ("Hola, a cuanto equivale la pension?", "precio", MSG_PRECIO),
        ("Hola, ¿permiten visita familiar al CAMPUS?", "otro", MSG_OTRO),
        ("¿CUÁNTO ES LA PENSIÓN?", "precio", MSG_PRECIO),
        ("¿Cuánto cuesta la carrera?", "precio", MSG_PRECIO),
        ("Qué precioso campus, ¿puedo visitarlo?", "otro", MSG_OTRO),
        ("", "vacia", MSG_VACIA),
        ("   ", "vacia", MSG_VACIA),
        ("¡Quiero saber el costo!", "precio", MSG_PRECIO),
        ("???", "vacia", MSG_VACIA),
    ],
)
def test_agente_completo(consulta, tipo, mensaje):
    agente = arma_grafo()
    assert agente.invoke({"consulta": consulta}) == {
        "consulta": consulta,
        "tipo_consulta": tipo,
        "mensaje": mensaje,
    }


@pytest.mark.parametrize(
    "palabra",
    [
        "pension",
        "pensión",
        "mensualidad",
        "precio",
        "dinero",
        "costo",
        "precios",
        "cuesta",
    ],
)
def test_clasifica_palabras_de_precio(palabra):
    assert clasifica({"consulta": "quiero saber " + palabra}) == {
        "tipo_consulta": "precio"
    }


@pytest.mark.parametrize("signo", ["¿", "?", "¡", "!", ".", ",", ":", ";", "(", ")"])
def test_clasifica_quita_signos(signo):
    assert clasifica({"consulta": signo + "precio" + signo}) == {
        "tipo_consulta": "precio"
    }


def test_elige_camino_tipo_invalido():
    with pytest.raises(ValueError):
        elige_camino({"tipo_consulta": "preci"})