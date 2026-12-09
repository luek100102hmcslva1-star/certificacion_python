#ejemplo con x crear un archivo nuevo
#ya existe se genera un error
try:
    with open("asistentes.txt", "x", encoding="utf-8") as archivo:
        archivo.write("hola queridos alumnos de 306 ")
        archivo.write("es un placer programar con ustedes")    
        print("Archivo creado")
except FileExistsError:
    print("El archivo ya existe")