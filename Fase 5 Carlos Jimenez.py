#Carlos Jose Jimenez Rodriguez FASE 5 FUNDAMENTOS DE PROGRAMACION - (213022B_2204) Grupo:213022_982

#Inventario de productos Categorizados por codigo, nombre, stock_disponible y stock_minimo

def Inventario ():
    inventario = [
    ["AR001", "Arete", 90, 50],
    ["AR002", "Anillo", 15, 75],
    ["AR003", "Collar", 45, 60],
    ["AR004", "Pulsera", 38, 40],
    ["AR005", "Reloj", 10, 10]
    ]
    return inventario

# Función para calcular la cantidad a pedir de un producto

def calcular_cantidad_pedir(stock_disponible, stock_minimo):
    if stock_disponible < stock_minimo:
        return stock_minimo - stock_disponible
    else:
        return 0
    
# Función para generar el reporte de pedidos

def generar_reporte_pedidos(inventario):
    for producto in inventario:
        codigo, nombre, stock_disponible, stock_minimo = producto
        cantidad_a_pedir = calcular_cantidad_pedir(stock_disponible, stock_minimo)
        print(f"Artículo: {codigo} - {nombre} - Cantidad a pedir: {cantidad_a_pedir}")

# Programa principal
mi_inventario = Inventario()
generar_reporte_pedidos(mi_inventario)