# valida_level
# valida_level("3") == 3
# valida_level("2") == 2
# valida_level("1") == 1
# valida_level("0") == pytest.raises con ValueError y su mensaje
# valida_level("4") == pytest.raises con ValueError y su mensaje
# valida_level("a") == pytest.raises con ValueError, int("a") no puede convertir ese texto en número

# generate_integer
# generate_integer(1) == en un for un rango entre 0 al 9
# generate_integer(2) == en un for un rango entre 10 al 99
# generate_integer(3) == en un for un rango entre 100 al 999
# generate_integer(5) == pytest.raises con ValueError y su mensaje

from professor import valida_level, generate_integer
import pytest

def test_valida_level_validos():
    assert valida_level("1") == 1
    assert valida_level("2") == 2
    assert valida_level("3") == 3

def test_valida_level_fuera_rango():
    with pytest.raises(ValueError, match="Nivel fuera de rango"):
        valida_level("0")
    with pytest.raises(ValueError, match="Nivel fuera de rango"):
        valida_level("4")

def test_valida_level_str():
    with pytest.raises(ValueError):
        valida_level("a")

def test_generate_integer_validos():
    for _ in range(100):
        valor = generate_integer(1)
        assert 0 <= valor <= 9
        valor = generate_integer(2)
        assert 10 <= valor <= 99
        valor = generate_integer(3)
        assert 100 <= valor <= 999

def test_generate_integer_invalido():
    with pytest.raises(ValueError, match="Nivel fuera de rango"):
        generate_integer(5)  
