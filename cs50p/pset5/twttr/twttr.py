# Especificacion

# caso minusculas

# shorten("hola") -> hl

# caso mayusculas

# shorten("ADIOS") -> DS

# caso numeros

# shorten("LM10") -> LM10

# caso puntuacion

# shorten("Oh my god!") -> h my gd!

# caso texto vacio

# shorten("") -> ""

def main():
    word = input("Input: ")
    print(f"Output: {shorten(word)}")

def shorten(word):
    vocales = {"a", "e", "i", "o", "u"}
    nueva_palabra = ""
    for letra in word:
        if letra.lower() not in vocales:
            nueva_palabra += letra
    return nueva_palabra

if __name__ == "__main__":
    main()