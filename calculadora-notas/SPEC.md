# Calculadora de notas para cualquier curso

## Qué hace
Calcula la nota mínima que se necesita en el examen final para aprobar un curso, con los pesos propios de cada curso. Va en un archivo nuevo, `calculadora-notas/calculadora_cursos.py`.

## Datos
Dos diccionarios:
- `curso`: nombre de cada evaluación → peso. Siempre incluye la clave `examen_final` (la incógnita) y al menos una evaluación más.
- `notas`: nombre de cada evaluación → nota (`int`) o lista de notas (se promedia). Tiene exactamente las claves de `curso` menos `examen_final`.

Ejemplo, Sistemas Operativos con las notas del caso 4:

```python
curso = {"practicas": 2, "ta": 2, "ex1": 3, "examen_final": 3}
notas = {"practicas": [15, 20, 19, 14, 15, 11], "ta": 20, "ex1": 11}
# nota_minima_examen_final(curso, notas) -> 1
```

Los nombres de las evaluaciones son libres. Solo `examen_final` es fijo. Cualquier evaluación puede ser una lista.

## Funciones

`promedio(notas: list[int]) -> float`
Devuelve el promedio de la lista, sin redondear. Lanza `ValueError` si la lista está vacía o alguna nota es inválida.

`validar(curso: dict, notas: dict) -> None`
Devuelve `None` si los datos son válidos; si no, lanza `ValueError`.

`nota_minima_examen_final(curso: dict, notas: dict) -> int`
Llama a `validar` y devuelve el menor entero que, puesto en `examen_final`, hace que el promedio del curso sea al menos 10.5. Puede ser negativo o 0 (ya aprobaste) o mayor que 20 (ya no alcanza).

`mensaje_curso(curso: dict, notas: dict) -> str`
Devuelve (no imprime) el mensaje para el resultado de `nota_minima_examen_final`, reutilizando `mensaje_resultado` de `calculadora_sisop.py`:

| Resultado | Mensaje |
|---|---|
| 0 o menos | `Ya aprobaste, no necesitas rendir el final` |
| 1 a 19 | `Necesitas N en el final para pasar el curso` |
| 20 | `Necesitas la nota maxima en el examen para pasar` |
| 21 o más | `Ya no puedes aprobar aunque saques 20` |

Ninguna función usa `input()`, imprime, lee archivos ni modifica los diccionarios que recibe.

## Varios cursos del ciclo
El nombre del curso no va dentro de `curso`, que solo tiene pesos. Para anotar todos los cursos, el nombre es la clave por fuera:

```python
ciclo = {"Sistemas Operativos": {"curso": curso, "notas": notas}}
```

Es solo una forma de guardar los datos: ninguna función recibe `ciclo`.

## Cálculo
- `P` = suma de todos los pesos, incluido el de `examen_final`.
- `A` = suma de peso × nota de las demás evaluaciones (para una lista, peso × promedio).
- Resultado = redondeo hacia arriba de `(10.5 × P − A) / peso de examen_final`.
- Las prácticas y demás listas **no** se redondean antes de ponderar.
- El cálculo debe ser exacto: un error de decimales no puede subir el resultado en un punto.

## Entradas inválidas (todas lanzan `ValueError`)

| Entrada | Ejemplo |
|---|---|
| `curso` o `notas` no es un diccionario | `curso = None` |
| Falta `examen_final` en `curso` | `{"ta": 2}` |
| `curso` sin otra evaluación | `{"examen_final": 3}` |
| Peso cero o negativo | `"ta": 0`, `"ta": -2` |
| Peso que no es `int` | `"ta": 0.2`, `"ta": "2"`, `"ta": True` |
| Falta una nota | `notas` sin `"ta"` |
| Sobra una clave en `notas` | `"lab": 15` |
| `examen_final` dentro de `notas` | `"examen_final": 12` |
| Lista de notas vacía | `"practicas": []` |
| Nota fuera del rango 0 a 20 | `-1`, `21`, `[15, 21]` |
| Nota que no es `int` | `"15"`, `15.0`, `15.5`, `True`, `None`, `(15, 16)` |

Las notas 0 y 20 son válidas.

## Criterio de aceptación
Está terminado cuando `test_calculadora_cursos.py` comprueba lo siguiente y pasa:

1. Con `curso` de Sistemas Operativos (2, 2, 3, 3):

| Caso | practicas | ta | ex1 | promedio de prácticas | resultado |
|---|---|---|---|---|---|
| 1 | 15, 20, 20, 18, 20, 13 | 20 | 8 | 106/6 | 2 |
| 2 | 20, 20, 20, 20, 20, 20 | 20 | 20 | 20 | -11 |
| 3 | 15, 20, 19, 15, 15, 15 | 18 | 9 | 16.5 | 3 |
| 4 | 15, 20, 19, 14, 15, 11 | 20 | 11 | 94/6 | 1 |

2. Otro curso: `{"controles": 1, "ex1": 2, "examen_final": 2}` con `{"controles": [12, 14, 16], "ex1": 10}` da 10.
3. Promedio periodico: `{"practicas": 7, "ta": 1, "examen_final": 2}` con `{"practicas": [9, 9, 9, 9, 9, 8, 8], "ta": 6}` da 19.
4. Resultado mayor que 20: `{"ex1": 1, "examen_final": 1}` con `{"ex1": 0}` da 21.
5. Exactitud: {"practicas": 21, "examen_final": 5} con {"practicas": [9, 9, 9, 9, 9, 8, 8]} da 18 (con float daría 19).
6. Cada fila de la tabla de entradas inválidas lanza `ValueError`; las notas 0 y 20 se aceptan.
7. `mensaje_curso` devuelve el texto exacto de cada fila de la tabla de mensajes, y lanza `ValueError` con entradas inválidas.
8. Los 59 tests actuales siguen pasando (`.venv/bin/python -m pytest` desde la raíz).

Los casos esperados se escriben como comentarios al inicio del archivo de tests antes de escribir los tests.

## Qué queda fuera
- Leer de un archivo.
- `input()`, menú, línea de comandos e imprimir en pantalla.
- Recorrer o resumir todos los cursos de `ciclo`.
- Eliminar la práctica más baja.
- Otra nota aprobatoria, otro redondeo o nota mínima obligatoria en el final.
- Despejar otra evaluación o más de una pendiente.
- Pesos o notas decimales.
- Modificar `calculadora_sisop.py` o sus tests.
