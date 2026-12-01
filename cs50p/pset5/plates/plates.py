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

def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    return longitud_valida(s) and empieza_dos_letras(s) and solo_alfanumericos(s) and numeros_al_final(s)

# En is_valid la func longitud va primero porq en esta con una entrada de una letra falla
def empieza_dos_letras(s):
    return s[0].isalpha() and s[1].isalpha()

def longitud_valida(s):
    return 2 <= len(s) <= 6 

def solo_alfanumericos(s):
    return s.isalnum()

def numeros_al_final(s):
    hay_numero = False
    for caracter in s:
        if caracter.isnumeric() and not hay_numero:
            hay_numero = True
            if int(caracter) == 0:
                return False
        elif caracter.isalpha() and hay_numero:
            return False    
        
    return True

if __name__ == "__main__":
    main()