import math
from fractions import Fraction

from calculadora_sisop import mensaje_resultado


def promedio(notas: list[int]) -> float:
    if not notas:
        raise ValueError("La lista de notas está vacía")
    for nota in notas:
        # type() en vez de isinstance() para rechazar True y False
        if type(nota) is not int or not 0 <= nota <= 20:
            raise ValueError(f"Nota inválida: {nota!r}")
    return sum(notas) / len(notas)


def validar(curso: dict, notas: dict) -> None:
    if not isinstance(curso, dict) or not isinstance(notas, dict):
        raise ValueError("curso y notas deben ser diccionarios")
    if "examen_final" not in curso:
        raise ValueError("Falta examen_final en curso")
    if len(curso) < 2:
        raise ValueError("curso necesita otra evaluación además de examen_final")
    for nombre, peso in curso.items():
        if type(peso) is not int or peso <= 0:
            raise ValueError(f"Peso inválido en {nombre!r}: {peso!r}")
    # También rechaza examen_final dentro de notas
    if notas.keys() != curso.keys() - {"examen_final"}:
        raise ValueError("notas no coincide con las evaluaciones de curso")
    for nota in notas.values():
        # promedio valida el rango y el tipo; una nota suelta va como lista de una
        promedio(nota if isinstance(nota, list) else [nota])


def nota_minima_examen_final(curso: dict, notas: dict) -> int:
    validar(curso, notas)
    total_pesos = sum(curso.values())
    acumulado = Fraction(0)
    for nombre, nota in notas.items():
        valor = Fraction(sum(nota), len(nota)) if isinstance(nota, list) else nota
        acumulado += curso[nombre] * valor
    # Fraction evita errores de decimales al redondear hacia arriba
    return math.ceil((Fraction(21, 2) * total_pesos - acumulado) / curso["examen_final"])


def mensaje_curso(curso: dict, notas: dict) -> str:
    return mensaje_resultado(nota_minima_examen_final(curso, notas))
