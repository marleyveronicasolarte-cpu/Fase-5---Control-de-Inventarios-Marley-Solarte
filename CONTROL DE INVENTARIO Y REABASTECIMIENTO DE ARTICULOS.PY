#NOMBRE ESTUDIANTE: MARLEY VERONICA SOLARTE RODRIGUEZ
#GRUPO: 213022_569
# PROGRAMA: INGENIERIA EN IA Y CIENCIAS DE DATOS 
#ESCUELA: ECBTI
#CODIGO FUENTE: AUDITORIA PROPIA
# PROBLEMA: 3 CONTROL DE INVENTARIO 

Inventario = [
    [201, "Lapiz", 100, 300],
    [202, "Block", 50, 40],
    [203, "Cuaderno", 70, 200],
    [204, "Borrador", 100, 100],
    [205, "Zacapunta", 30, 80]
] 

def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad_a_pedir = stock_minimo -stock_actual
    else:
        cantidad_a_pedir = 0

    return cantidad_a_pedir

print("==============================")
print("         INFORME DE REABASTECIMIENTO DE ARTICULOS")
print("==============================")

for articulo in Inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_reabastecimiento(stock_actual, stock_minimo)

    print("**********************************")
    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Cantidad a solicitar:", cantidad)

    print("==============================")
    print("      FIN DEL INFORME")
    print("==============================")

