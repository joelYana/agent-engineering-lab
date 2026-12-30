# Agente mínimo de admisión

## Qué hace
Agente que recibe el mensaje esperado por parte del postulante, lo lee y decide qué camino tomar para responder a la consulta.

## Claves del estado
consulta: str  
tipo_consulta: str  
mensaje: str

## Nodos
- clasifica -> lee consulta, escribe tipo_consulta. En este orden:
1. Si la consulta está vacía, si no tiene texto, o solo tiene espacios o signos, es 'vacia'.
2. Si no, la pasa a minúsculas, le quita los signos ¿ ? ¡ ! . , : ; ( ) de los bordes de cada palabra y la separa en palabras.
   Si alguna palabra es igual a una de esta lista, es "precio": "pension", "pensión", "mensualidad", "precio", "dinero", "costo", "precios", "cuesta".
3. Si no, es "otro".

- responde_precio -> no lee, escribe mensaje: "Déjame revisar el catálogo según la escala".
- responde_otro -> no lee, escribe mensaje: "Lo reviso, un momento por favor".
- pide_consulta -> no lee, escribe mensaje: "Escríbame su consulta, por favor".

## Cómo se elige el camino
Después de clasifica, según tipo_consulta:
- "precio" -> responde_precio
- "otro" -> responde_otro
- "vacia" -> pide_consulta

elige_camino escoge que ruta toma despues de la clasificación
arma_grafo devuelve el agente compilado

## Criterios de aceptación
1. Si la consulta contiene una palabra de la lista, en mayúsculas o minúsculas, tipo_consulta es "precio".
2. Si la consulta contiene, por ejemplo, la palabra "precioso" y ninguna palabra de la lista, tipo_consulta es "otro". Se debe leer por palabras.
3. Si la consulta no tiene texto o solo espacios o signos, tipo_consulta es "vacia".
4. Si tipo_consulta es "precio", el mensaje que debe salir es "Déjame revisar el catálogo según la escala".
5. Si tipo_consulta es "otro", el mensaje que debe salir es "Lo reviso, un momento por favor".
6. Si tipo_consulta es "vacia", el mensaje que debe salir es "Escríbame su consulta, por favor".
7. La clave 'consulta' no debe cambiar.
8. Si tipo_consulta no es 'precio', 'otro' ni 'vacia', elige_camino lanza ValueError.

## Casos

| # | consulta | tipo_consulta | mensaje |
|---|---|---|---|
| 1 | Hola, a cuanto equivale la pension? | precio | Déjame revisar el catálogo según la escala |
| 2 | Hola, ¿permiten visita familiar al CAMPUS? | otro | Lo reviso, un momento por favor |
| 3 | ¿CUÁNTO ES LA PENSIÓN? | precio | Déjame revisar el catálogo según la escala |
| 4 | ¿Cuánto cuesta la carrera? | precio | Déjame revisar el catálogo según la escala |
| 5 | Qué precioso campus, ¿puedo visitarlo? | otro | Lo reviso, un momento por favor |
| 6 | `""` | vacia | Escríbame su consulta, por favor |
| 7 | `"   "` | vacia | Escríbame su consulta, por favor |
| 8 | ¡Quiero saber el costo! | precio | Déjame revisar el catálogo según la escala |
| 9 | ??? | vacia | Escríbame su consulta, por favor |


## Qué queda fuera
- Preguntas de precio con palabras no listadas.
- Errores de tipeo.
- Más de una consulta seguida.
- Palabras unidas por un signo sin espacio, como 'Hola,precio'