# Matriz: [nombre del producto, categoria, precio base]
productos = [
    ["Jugo natural", "Bebidas", 12000],
    ["Cafe", "Bebidas", 8000],
    ["Hamburguesa", "Comidas", 18000],
    ["Limonada especial", "Bebidas", 10000],
    ["Ensalada", "Comidas", 14000],
    ["Torta de chocolate", "Postres", 11000]
]

# Parametros de la promocion
categoria_objetivo = "Bebidas"
umbral = 10000
descuento = 0.15


# Funcion que calcula el precio final de un producto
def calcular_precio_final(categoria, precio_base):
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base * (1 - descuento)
    else:
        precio_final = precio_base

    return precio_final


# Recorrer la matriz y mostrar el informe
print("INFORME DE PROMOCIONES DEL RESTAURANTE")
print("--------------------------------------")

for producto in productos:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Precio base: $", format(precio_base, ",.0f"), sep="")
    print("Precio final: $", format(precio_final, ",.0f"), sep="")
    print("--------------------------------------")
