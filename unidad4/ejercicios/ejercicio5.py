"""programa que calcula el doble de un entero"""
texto = input("número entero:")
try:
    numero= int(texto)
except ValueError:    
    print("el dato no es un entero")
else:    
    print(f"el doble es {numero*2}")


    