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
