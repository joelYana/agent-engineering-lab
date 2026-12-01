# Entrada: heLLo  -> Salida esperada: $0
# Entrada: Hey  -> Salida esperada: $20
# Entrada:   hello  -> Salida esperada: $0
# Entrada:  There you are  -> Salida esperada: $100
# Entrada: Hi  -> Salida esperada: $20
# Entrada: Oh hello  -> Salida esperada: $100

def main():
    greeting = input("Greeting: ")
    print(f"${value(greeting)}")

def value(greeting):
    greeting = greeting.lstrip().lower()
    
    if greeting.startswith('hello'):
        return 0
    elif greeting.startswith('h'):
        return 20
    else:
        return 100

if __name__ == "__main__":
    main()