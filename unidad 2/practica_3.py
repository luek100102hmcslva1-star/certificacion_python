def crear_perfil(nombre,**datos):
    return{"nombre":nombre,**datos}
perfil1=crear_perfil("Ana",control="21010",semestre="3",carrera="Programacion")
print(perfil1["control"],perfil1["nombre"],perfil1["semestre"],perfil1["carrera"])
perfil2=crear_perfil("Carlos",control="25461",semestre="3",carrera="Ventas")
print(perfil2["control"],perfil2["nombre"],perfil2["semestre"],perfil2["carrera"])