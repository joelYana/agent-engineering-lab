# casos empieza al menos dos letras
# is_valid("HE") retorna True
# is_valid("H2") retorna False

# casos max 6 caracteres min 2
# is_valid("HELLOO") retorna True
# is_valid("HALLOOU") retorna False
# is_valid("H") retorna False

# caso numeros al final y no comenzando en 0
# is_valid("HOLA50") retorna True
# is_valid("HALL2A") retorna False
# is_valid("HAL025") retorna False

# caso puntuacion y espacios
# is_valid("HA L") retorna False
# is_valid("HA_") retorna False

from plates import is_valid

def test_empieza_dos_letras():
    assert is_valid("HE") 
    assert not is_valid("H2") 

def test_max_6_min_2():
    assert is_valid("HELLOO") 
    assert not is_valid("HALLOOU") 
    assert not is_valid("H")

def test_num_final_no_0():
    assert is_valid("HOLA50") 
    assert not is_valid("HALL2A") 
    assert not is_valid("HAL025") 

def test_puntuacion_espacios():
    assert not is_valid("HA L") 
    assert not is_valid("HA_") 