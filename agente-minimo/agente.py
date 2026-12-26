from typing import TypedDict

class State(TypedDict):
    consulta: str
    tipo_consulta: str
    mensaje: str

def clasifica(state):
    raise NotImplementedError

def responde_precio(state):
    return {"mensaje":"Déjame revisar el catálogo según la escala"}  

def responde_otro(state):
    return {"mensaje":"Lo reviso, un momento por favor"}  

def pide_consulta(state):
    return {"mensaje":"Escríbame su consulta, por favor"}  