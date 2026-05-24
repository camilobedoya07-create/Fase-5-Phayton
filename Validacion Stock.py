# MATRIZ DEL INVENTARIO
inventario = [
    ["A01", "Arroz", 5, 10],
    ["A02", "Azúcar", 12, 10],
    ["A03", "Aceite", 3, 8],
    ["A04", "Leche", 15, 15],
    ["A05", "Café", 2, 6]
]

def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

print("LISTA DE PEDIDOS\n")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("Artículo:", nombre)
    print("Cantidad a pedir:", cantidad_pedir)
    print("------------------------")