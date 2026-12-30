from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    consulta: str
    tipo_consulta: str
    mensaje: str 

def clasifica(state):
    texto = state["consulta"].strip().lower()
    signos = "¿?¡!.,:;()"

    if texto.strip(signos + " ") == "":
        return {"tipo_consulta":"vacia"}    

    palabras_precio = ["pension", "pensión", "mensualidad", "precio", "dinero", "costo",
                        "precios", "cuesta"]  

    for palabra in texto.split():
        palabra_limpia = palabra.strip(signos)
        if palabra_limpia in palabras_precio:
            return {"tipo_consulta": "precio"}

    return {"tipo_consulta": "otro"}

def responde_precio(state):
    return {"mensaje":"Déjame revisar el catálogo según la escala"}  

def responde_otro(state):
    return {"mensaje":"Lo reviso, un momento por favor"}  

def pide_consulta(state):
    return {"mensaje":"Escríbame su consulta, por favor"}  

def elige_camino(state):
    if state["tipo_consulta"] == "precio":
        return "responde_precio"
    elif state["tipo_consulta"] == "otro":
        return "responde_otro"
    elif state["tipo_consulta"] == "vacia":
        return "pide_consulta"
    else:
        raise ValueError(f"Tipo desconocido: {state['tipo_consulta']}")

def arma_grafo():
    builder = StateGraph(State)

    builder.add_node("clasifica", clasifica)
    builder.add_node("responde_precio", responde_precio)
    builder.add_node("responde_otro", responde_otro)
    builder.add_node("pide_consulta", pide_consulta)

    builder.add_edge(START, "clasifica")
    builder.add_conditional_edges("clasifica", elige_camino)
    builder.add_edge("responde_precio", END)
    builder.add_edge("responde_otro", END)
    builder.add_edge("pide_consulta", END)

    return builder.compile()