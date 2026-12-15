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
    raise NotImplementedError


def mensaje_curso(curso: dict, notas: dict) -> str:
    raise NotImplementedError
