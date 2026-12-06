# Problema 2 - Menu Restaurante
# Yenifer Carolina Lopez Criollo - Grupo 213022_813

# Definir constantes
CATEGORIA_OBJETIVO = "Plato Fuerte"
UMBRAL = 25000
DESCUENTO = 0.15

# Crear matriz menu con 8 productos
# [nombre, categoria, precio_base]
menu = [
    ["Bandeja Paisa", "Plato Fuerte", 32000],
    ["Sancocho de Gallina", "Plato Fuerte", 28000],
    ["Arroz con Pollo", "Plato Fuerte", 22000],
    ["Caldo de Costilla", "Entrada", 18000],
    ["Empanadas", "Entrada", 8000],
    ["Limonada", "Bebida", 9000],
    ["Brownie", "Postre", 16000],
    ["Flan", "Postre", 12000]
]

# Definir funcion para calcular precio final
def calcular_precio_final(categoria, precio_base):
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL:
        precio_final = precio_base * (1 - DESCUENTO)
    else:
        precio_final = precio_base
    return precio_final

# Programa principal - recorrer el menu
print("--- MENU RESTAURANTE CON DESCUENTO ---")
print("")

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    precio_final = calcular_precio_final(categoria, precio_base)

    print(f"Producto: {nombre}")
    print(f"Categoria: {categoria}")
    print(f"Precio base: {precio_base}")
    print(f"Precio final: {precio_final}")
    print("-----------------------------")
