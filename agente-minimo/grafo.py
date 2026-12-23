# Claves del estado:
# consulta (str):   viene al inicio, no la escribe ningún nodo
# tipo_consulta (str):    la escribe el nodo 1
# mensaje (str): la escribe el nodo 2

# Regla del nodo 1: se pasa la consulta a minúsculas; si contiene "pension",
# "pensión", "mensualidad", "precio" o "dinero", es "precio"; si no, es "otro"

# Caso 1: consulta acerca del precio
# Inicio:            {"consulta": "Hola, a cuanto equivale la pension?"}
# Después de nodo 1: {"consulta": "Hola, a cuanto equivale la pension?", "tipo_consulta": "precio"}
# Después de nodo 2: {"consulta": "Hola, a cuanto equivale la pension?", "tipo_consulta": "precio", "mensaje": "Dejame revisar el catalogo segun la escala"}

# Caso 2: consulta sobre visita al campus
# Inicio:            {"consulta": "Hola, permiten visita familiar al CAMPUS?"}
# Después de nodo 1: {"consulta": "Hola, permiten visita familiar al CAMPUS?", "tipo_consulta": "otro"}
# Después de nodo 2: {"consulta": "Hola, permiten visita familiar al CAMPUS?", "tipo_consulta": "otro", "mensaje": "Lo reviso, un momento por favor"}

# Caso 3: consulta de precio en mayúsculas y con tilde
# Inicio:            {"consulta": "¿CUÁNTO ES LA PENSIÓN?"}
# Después de nodo 1: {"consulta": "¿CUÁNTO ES LA PENSIÓN?", "tipo_consulta": "precio"}
# Después de nodo 2: {"consulta": "¿CUÁNTO ES LA PENSIÓN?", "tipo_consulta": "precio", "mensaje": "Dejame revisar el catalogo segun la escala"}

from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    consulta: str
    tipo_consulta: str
    mensaje: str

def node_1(state):
    texto = state["consulta"].lower()   # la consulta del estado, en minúsculas
    palabras = ["pension", "pensión", "mensualidad", "precio", "dinero"]  
    for palabra in palabras:
        if palabra in texto:              # ¿la palabra está dentro del texto?
            return {"tipo_consulta": "precio"}     # la clave que escribe este nodo, con "precio"
    return {"tipo_consulta":"otro"}             # si ninguna apareció

def node_2(state):
    if state["tipo_consulta"] == "precio":
        return {"mensaje":"Dejame revisar el catalogo segun la escala"}  
    else:
        return {"mensaje":"Lo reviso, un momento por favor"}  

builder = StateGraph(State)

builder.add_node("node_1", node_1)
builder.add_node("node_2", node_2)

builder.add_edge(START, "node_1")
builder.add_edge("node_1", "node_2")
builder.add_edge("node_2", END)

graph = builder.compile()
print(graph.invoke({"consulta": "Hola, a cuanto equivale la pension?"}))
print(graph.invoke({"consulta": "Hola, permiten visita familiar al CAMPUS?"}))
print(graph.invoke({"consulta": "¿CUÁNTO ES LA PENSIÓN?"}))