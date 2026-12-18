# Casos esperados (ver SPEC.md)

# Sistemas Operativos: curso = practicas 2, ta 2, ex1 3, examen_final 3
# Caso 1: prácticas 15, 20, 20, 18, 20, 13; ta 20; ex1 8 -> promedio 106/6, resultado 2
# Caso 2: prácticas 20, 20, 20, 20, 20, 20; ta 20; ex1 20 -> promedio 20, resultado -11
# Caso 3: prácticas 15, 20, 19, 15, 15, 15; ta 18; ex1 9 -> promedio 16.5, resultado 3
# Caso 4: prácticas 15, 20, 19, 14, 15, 11; ta 20; ex1 11 -> promedio 94/6, resultado 1

# Otro curso: controles 1, ex1 2, examen_final 2; controles 12, 14, 16; ex1 10 -> 10
# Promedio periódico: practicas 7, ta 1, examen_final 2;
#   prácticas 9, 9, 9, 9, 9, 8, 8; ta 6 -> 19
# Exactitud: practicas 21, examen_final 5; prácticas 9, 9, 9, 9, 9, 8, 8 -> 18 (con float sale 19)
# Mayor que 20: ex1 1, examen_final 1; ex1 0 -> 21

# Entradas inválidas (todas -> ValueError)
# - curso o notas no es un diccionario
# - falta examen_final en curso
# - curso sin otra evaluación
# - peso cero o negativo
# - peso que no es int: 0.2, "2", True
# - falta una nota
# - sobra una clave en notas
# - examen_final dentro de notas
# - lista de notas vacía
# - nota fuera de 0 a 20: -1, 21, [15, 21]
# - nota que no es int: "15", 15.0, 15.5, True, None, (15, 16)
# Las notas 0 y 20 son válidas.
# promedio lanza ValueError con lista vacía o con alguna nota inválida.

# Mensajes de mensaje_curso
# curso ex1 3, examen_final 1:
#   ex1 20 -> -18 -> "Ya aprobaste, no necesitas rendir el final"
#   ex1 14 ->   0 -> "Ya aprobaste, no necesitas rendir el final"
# curso ex1 1, examen_final 1:
#   ex1 20 ->   1 -> "Necesitas 1 en el final para pasar el curso"
#   ex1 2  ->  19 -> "Necesitas 19 en el final para pasar el curso"
#   ex1 1  ->  20 -> "Necesitas la nota maxima en el examen para pasar"
#   ex1 0  ->  21 -> "Ya no puedes aprobar aunque saques 20"

# Los diccionarios no cambian: tras llamar a nota_minima_examen_final con los
# datos del caso 4, curso y notas son iguales a sus copias.

import copy

import pytest

from calculadora_cursos import (
    mensaje_curso,
    nota_minima_examen_final,
    promedio,
    validar,
)

CURSO_SISOP = {"practicas": 2, "ta": 2, "ex1": 3, "examen_final": 3}
NOTAS_SISOP = {"practicas": [15, 20, 19, 14, 15, 11], "ta": 20, "ex1": 11}


@pytest.mark.parametrize(
    "practicas, ta, ex1, resultado",
    [
        ([15, 20, 20, 18, 20, 13], 20, 8, 2),
        ([20, 20, 20, 20, 20, 20], 20, 20, -11),
        ([15, 20, 19, 15, 15, 15], 18, 9, 3),
        ([15, 20, 19, 14, 15, 11], 20, 11, 1),
    ],
    ids=["caso1", "caso2", "caso3", "caso4"],
)
def test_nota_minima_sisop(practicas, ta, ex1, resultado):
    notas = {"practicas": practicas, "ta": ta, "ex1": ex1}
    assert nota_minima_examen_final(CURSO_SISOP, notas) == resultado


@pytest.mark.parametrize(
    "practicas, esperado",
    [
        ([15, 20, 20, 18, 20, 13], 106 / 6),
        ([20, 20, 20, 20, 20, 20], 20),
        ([15, 20, 19, 15, 15, 15], 16.5),
        ([15, 20, 19, 14, 15, 11], 94 / 6),
    ],
    ids=["caso1", "caso2", "caso3", "caso4"],
)
def test_promedio(practicas, esperado):
    assert promedio(practicas) == pytest.approx(esperado)


@pytest.mark.parametrize(
    "notas",
    [[], [-1], [15, 21], ["15"], [15.0], [15.5], [True], [None], [(15, 16)]],
    ids=repr,
)
def test_promedio_invalido(notas):
    with pytest.raises(ValueError):
        promedio(notas)


@pytest.mark.parametrize(
    "curso, notas, resultado",
    [
        (
            {"controles": 1, "ex1": 2, "examen_final": 2},
            {"controles": [12, 14, 16], "ex1": 10},
            10,
        ),
        (
            {"practicas": 7, "ta": 1, "examen_final": 2},
            {"practicas": [9, 9, 9, 9, 9, 8, 8], "ta": 6},
            19,
        ),
        ({"ex1": 1, "examen_final": 1}, {"ex1": 0}, 21),
        ({"practicas": 21, "examen_final": 5},
          {"practicas": [9, 9, 9, 9, 9, 8, 8]}, 18),
    ],
    ids=["otro_curso", "promedio_periodico", "mayor_que_20", "exactitud"],
)
def test_nota_minima_otros_cursos(curso, notas, resultado):
    assert nota_minima_examen_final(curso, notas) == resultado



def con_peso(peso):
    """Datos de Sisop cambiando solo el peso de ta."""
    return {**CURSO_SISOP, "ta": peso}, NOTAS_SISOP


def con_nota(nota):
    """Datos de Sisop cambiando solo la nota de ta."""
    return CURSO_SISOP, {**NOTAS_SISOP, "ta": nota}


def sin_clave(datos, clave):
    return {k: v for k, v in datos.items() if k != clave}


INVALIDAS = {
    "curso_no_dict": (None, NOTAS_SISOP),
    "notas_no_dict": (CURSO_SISOP, None),
    "falta_examen_final": (sin_clave(CURSO_SISOP, "examen_final"), NOTAS_SISOP),
    "sin_otra_evaluacion": ({"examen_final": 3}, {}),
    "peso_cero": con_peso(0),
    "peso_negativo": con_peso(-2),
    "peso_decimal": con_peso(0.2),
    "peso_texto": con_peso("2"),
    "peso_bool": con_peso(True),
    "falta_nota": (CURSO_SISOP, sin_clave(NOTAS_SISOP, "ta")),
    "sobra_clave": (CURSO_SISOP, {**NOTAS_SISOP, "lab": 15}),
    "examen_final_en_notas": (CURSO_SISOP, {**NOTAS_SISOP, "examen_final": 12}),
    "lista_vacia": (CURSO_SISOP, {**NOTAS_SISOP, "practicas": []}),
    "nota_menor_que_0": con_nota(-1),
    "nota_mayor_que_20": con_nota(21),
    "nota_fuera_de_rango_en_lista": con_nota([15, 21]),
    "nota_texto": con_nota("15"),
    "nota_float_entero": con_nota(15.0),
    "nota_decimal": con_nota(15.5),
    "nota_bool": con_nota(True),
    "nota_none": con_nota(None),
    "nota_tupla": con_nota((15, 16)),
}


@pytest.mark.parametrize(
    "funcion", [validar, nota_minima_examen_final, mensaje_curso]
)
@pytest.mark.parametrize("curso, notas", INVALIDAS.values(), ids=INVALIDAS.keys())
def test_entradas_invalidas(funcion, curso, notas):
    with pytest.raises(ValueError):
        funcion(curso, notas)


@pytest.mark.parametrize("nota", [0, 20, [0, 20]], ids=repr)
def test_notas_limite_validas(nota):
    curso, notas = con_nota(nota)
    assert validar(curso, notas) is None


@pytest.mark.parametrize(
    "peso_ex1, ex1, mensaje",
    [
        (3, 20, "Ya aprobaste, no necesitas rendir el final"),
        (3, 14, "Ya aprobaste, no necesitas rendir el final"),
        (1, 20, "Necesitas 1 en el final para pasar el curso"),
        (1, 2, "Necesitas 19 en el final para pasar el curso"),
        (1, 1, "Necesitas la nota maxima en el examen para pasar"),
        (1, 0, "Ya no puedes aprobar aunque saques 20"),
    ],
    ids=["negativo", "cero", "uno", "diecinueve", "veinte", "veintiuno"],
)
def test_mensaje_curso(peso_ex1, ex1, mensaje):
    curso = {"ex1": peso_ex1, "examen_final": 1}
    assert mensaje_curso(curso, {"ex1": ex1}) == mensaje


def test_no_modifica_los_diccionarios():
    curso = copy.deepcopy(CURSO_SISOP)
    notas = copy.deepcopy(NOTAS_SISOP)
    curso_original = copy.deepcopy(curso)
    notas_original = copy.deepcopy(notas)

    nota_minima_examen_final(curso, notas)

    assert curso == curso_original
    assert notas == notas_original
