from cs50p.pset5.twttr.twttr import shorten

def test_minusculas():
    assert shorten("hola") == "hl"

def test_mayusculas():
    assert shorten("ADIOS") == "DS"

def test_numeros():
    assert shorten("LM10") == "LM10"

def test_puntuaciones():
    assert shorten("Oh god!") == "h gd!"

def test_texto_vacio():
    assert shorten("") == ""