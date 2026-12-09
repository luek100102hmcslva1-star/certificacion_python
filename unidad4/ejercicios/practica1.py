def suma(a,b):
    return a + b
def resta(a,b): 
    return a - b
def multiplicacion(a,b): 
    return a * b
def divison(a,b): 
    return a / b
try:
    numero1 = float(input("ingresa el primer numero"))
    numero2 = float(input("ingresa el segundo numero"))
    
    print("\n resultados")
    print("suma:",suma(numero1,numero2))
    print("resta:",resta(numero1,numero2))
    print("multiplicacion:",multiplicacion(numero1,numero2))
    print("division:",divison(numero1,numero2))
except ValueError:    
    print("debes ingresar numeros ")
except ZeroDivisionError:
    print("no se puede dividir entre cero")
else:
    print("la operaciones se realizaron correctamente")    
finally:
    print("fin del programa")    