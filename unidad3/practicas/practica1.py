plantilla = "|Nombre:|{}|Edad:|{}años|Peso:|{:.2f}"
nombre = "kevin"
edad = 16
peso = 50.00
expresion = plantilla.format(nombre, edad, peso)
print(expresion)