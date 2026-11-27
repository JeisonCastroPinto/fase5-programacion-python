# Problema 3: Control de inventario

# Problema 3: Control de inventario

inventario = [
    ["A001", "Laptop", 3, 10],
    ["A002", "Mouse", 15, 20],
    ["A003", "Teclado", 8, 8],
    ["A004", "Monitor", 2, 5],
    ["A005", "Impresora", 1, 4]
]

def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

print("LISTA DE REABASTECIMIENTO")

for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    print(nombre, "-", cantidad)
    
