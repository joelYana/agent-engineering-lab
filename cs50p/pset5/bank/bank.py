# Entrada: value("heLLo") -> retorna 0
# Entrada: value("Hey") -> retorna 20
# Entrada: value("  hello") -> retorna 0
# Entrada: value("There you are") -> retorna 100
# Entrada: value("Hi") -> retorna 20
# Entrada: value("Oh hello") -> retorna 100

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