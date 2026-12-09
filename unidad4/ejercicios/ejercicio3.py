texto=input("¿cuantos boletos necesitas?")
try:
    cantidad=int(texto)
    print(f"boletos salicitados:{cantidad}")
except ValueError:    
    print(f"escribe un numero entero")
print("fin del registro")    

