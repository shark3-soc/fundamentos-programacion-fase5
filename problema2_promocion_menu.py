#Juan Francisco Orozco Arzuaga
#213022_88
#Ingenieria Telecomunicaciones
#CEAD Valledupar
def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    """
    Calcula el precio final de un producto aplicando un 15% de descuento
    si pertenece a la categoría objetivo y su precio base supera el umbral.
    """
    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral:
        descuento = precio_base * 0.15
        return precio_base - descuento
    else:
        return precio_base


def mostrar_menu_promocional(matriz_menu, categoria_objetivo, umbral):
    """
    Recorre la matriz de productos e imprime el nombre, precio base y precio final.
    """
    print("=" * 65)
    print(f"   REPORTE DE PROMOCIONES - RESTAURANTE")
    print(f"   Condición: 15% DTO en '{categoria_objetivo}' mayores a ${umbral:,.0f}")
    print("=" * 65)
    print(f"{'Producto':<25} | {'Precio Base':<15} | {'Precio Final':<15}")
    print("-" * 65)

    for producto in matriz_menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(
            categoria, precio_base, categoria_objetivo, umbral
        )

        print(f"{nombre:<25} | ${precio_base:>13,.0f} | ${precio_final:>13,.0f}")

    print("=" * 65)


def main():
    # Matriz con formato: [Nombre del producto, Categoría, Precio base]
    menu = [
        ["Churrasco Argentino", "Platos Fuertes", 45000],   # Aplica descuento
        ["Salmón a la Plancha", "Platos Fuertes", 42000],   # Aplica descuento
        ["Pasta Carbonara", "Platos Fuertes", 28000],       # No supera umbral
        ["Limonada de Coco", "Bebidas", 12000],             # Otra categoría
        ["Cheesecake de Frutos", "Postres", 15000],         # Otra categoría
        ["Empanadas Criollas", "Entradas", 14000],          # Otra categoría
        ["Punta de Anca", "Platos Fuertes", 38000]          # Aplica descuento
    ]

    # Parámetros de la promoción definidos previamente
    categoria_promocion = "Platos Fuertes"
    umbral_minimo = 30000

    mostrar_menu_promocional(menu, categoria_promocion, umbral_minimo)


if __name__ == "__main__":
    main()

