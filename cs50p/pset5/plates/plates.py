# Especificacion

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