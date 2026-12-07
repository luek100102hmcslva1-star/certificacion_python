def convertir(texto):
    try:
        return int(texto)
    except ValueError:
        return "Error: El texto ingresado no es un número válido."

print(convertir("ocho")) 
print(convertir("8"))     