"""Eliminar un borrador y avisar si el archivo no exite"""
import os #perimite eliminar un archivo con os.remove()
try:
    #buscar el archivo en la carpeta de trabajo e intentar eliminarlo
    os.remove("grupo_nuevo.txt")
except FileExistsError:
    #si python no encuntra el archivo muestra este aviso
    print("el archivo ya no existe")
