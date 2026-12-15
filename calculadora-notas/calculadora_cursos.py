def promedio(notas: list[int]) -> float:
    if not notas:
        raise ValueError("La lista de notas está vacía")
    for nota in notas:
        # type() en vez de isinstance() para rechazar True y False
        if type(nota) is not int or not 0 <= nota <= 20:
            raise ValueError(f"Nota inválida: {nota!r}")
    return sum(notas) / len(notas)


def validar(curso: dict, notas: dict) -> None:
    raise NotImplementedError


def nota_minima_examen_final(curso: dict, notas: dict) -> int:
    raise NotImplementedError


def mensaje_curso(curso: dict, notas: dict) -> str:
    raise NotImplementedError
