p1=12.3
p2=14.8
p3=25.2
def venta_neta(p1, p2, p3):
    neta = p1 + p2 + p3
    return neta
def calcular_iva(neta): 
    iva = neta * 0.16
    return iva
def compra_total(neta,iva):
    total = neta + iva
    print("neta",neta)
    print("iva",iva)
    print("compra total",total)
resultado_neta = venta_neta(p1,p2,p3)
resultado_iva = calcular_iva(resultado_neta)
compra_total = (resultado_neta,resultado_iva)