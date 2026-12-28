from typing import TypedDict

class State(TypedDict):
    consulta: str
    tipo_consulta: str
    mensaje: str 

def clasifica(state):
    texto = state["consulta"].strip().lower()
    if texto == "":
        return {"tipo_consulta":"vacia"}    

    palabras_precio = ["pension", "pensión", "mensualidad", "precio", "dinero", "costo",
                        "precios", "cuesta"]  
    signos = "¿?¡!.,"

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
    else:
        return "pide_consulta"

def arma_grafo():
    raise NotImplementedError