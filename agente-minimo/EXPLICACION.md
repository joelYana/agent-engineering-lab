# Explicación de agente.py

## State

Guarda tres claves de tipo texto:

- `consulta`: la escribe el postulante.
- `tipo_consulta`: la escribe el nodo `clasifica`.
- `mensaje`: la escribe uno de los tres nodos de respuesta.

## clasifica

1. Lee `consulta`, le quita los espacios de los extremos y la pasa a minúsculas.
2. Define los signos que un postulante puede escribir pegados a una palabra.
3. Si al quitar signos y espacios no queda nada, el tipo es "vacia".
4. Define las palabras que indican una consulta de precio.
5. Recorre la consulta palabra por palabra y le quita los signos a cada una.
6. Si la palabra limpia está en la lista, el tipo es "precio".
7. Si ninguna está, el tipo es "otro".

Compara palabras completas porque antes "precioso" salía como precio, solo por contener "precio".

## Los tres nodos de mensaje

- Reciben `state` porque LangGraph siempre le pasa el estado a cada nodo. Sin ese parámetro saldría un `TypeError`.
- Devuelven un diccionario porque, con solo el texto, no se sabría en qué clave guardarlo.

## elige_camino

- No es un nodo: no cambia el estado. Lee `tipo_consulta` y devuelve el nombre del nodo que sigue.
- Lanza un error si el tipo no existe. Antes, un error en mi código terminaba en `pide_consulta`: le pedía al postulante una consulta que ya había escrito, y nada avisaba.

## arma_grafo

1. Crea el grafo con `State`.
2. Agrega los cuatro nodos.
3. Conecta `START` con `clasifica`.
4. Agrega la arista condicional: después de `clasifica`, `elige_camino` decide qué nodo sigue.
5. Conecta los tres nodos de respuesta con `END`.
6. Devuelve el grafo compilado.

## Ejemplo: "¿Cuánto cuesta la carrera?"

1. `clasifica` encuentra "cuesta" y escribe `tipo_consulta: "precio"`.
2. `elige_camino` lee "precio" y devuelve "responde_precio".
3. `responde_precio` escribe `mensaje: "Déjame revisar el catálogo según la escala"`.
4. El grafo llega a `END`.