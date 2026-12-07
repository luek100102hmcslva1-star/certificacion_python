"""---AQUI COLOCAR EL NOMBRE COMPLETO DEL ALUMNO--"""
def convertir_a_metros(texto):
    try:
        cm = float(texto)
    except ValueError:
        print("Aviso: entrada inválida")
    else:
        print(cm / 100)

convertir_a_metros("250")
convertir_a_metros("dos")
