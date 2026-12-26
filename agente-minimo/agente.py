from typing import TypedDict

class State(TypedDict):
    consulta: str
    tipo_consulta: str
    mensaje: str

def clasifica(state):
    raise NotImplementedError

def responde_precio(state):
    raise NotImplementedError

def responde_otro(state):
    raise NotImplementedError

def pide_consulta(state):
    raise NotImplementedError