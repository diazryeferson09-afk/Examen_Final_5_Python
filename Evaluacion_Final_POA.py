# ==========================================
# PROBLEMA 2 - MENÚ DE RESTAURANTE
# ==========================================

# Matriz del menú:
# [Nombre del Producto, Categoría, Precio Base]

menu = [
    ["Hamburguesa Especial", "Comida Rapida", 25000],
    ["Pizza Familiar", "Comida Rapida", 42000],
    ["Ensalada Cesar", "Saludable", 18000],
    ["Jugo Natural", "Bebida", 9000],
    ["Pasta Alfredo", "Italiana", 32000],
    ["Sushi Roll", "Japonesa", 40000]
]

# Categoría objetivo para aplicar descuento
categoria_objetivo = "Comida Rapida"

# Precio mínimo para aplicar descuento
umbral_precio = 20000

# Función para calcular el precio final
def calcular_precio_final(categoria, precio_base):

    # Verifica si cumple las condiciones
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base

    return precio_final


# ==========================================
# MOSTRAR RESULTADOS
# ==========================================

print("========= MENÚ DEL RESTAURANTE =========\n")

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Llamado de la función
    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio Base: $", precio_base)
    print("Precio Final: $", round(precio_final))
    print("-----------------------------------")