def calcular_precio_final(producto, categoria_objetivo, umbral_precio):
    """
    Calcula el precio unitario final aplicando un 15 % de descuento
    si pertenece a la categoría objetivo y supera el umbral de precio.
    """
    nombre, categoria, precio_base = producto

    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        return precio_base - descuento
    
    return precio_base


def buscar_producto(menu, nombre_buscado):
    """
    Busca un producto en la matriz por su nombre (sin importar mayúsculas/minúsculas).
    """
    for producto in menu:
        if producto[0].lower() == nombre_buscado.strip().lower():
            return producto
    return None


def verificar_compra(menu, categoria_promo, umbral):
    """
    Solicita producto y cantidad al usuario, verifica la promoción
    y calcula el total a pagar.
    """
    nombre_usuario = input("\nIngresa el nombre exacto del producto que deseas comprar: ")
    producto = buscar_producto(menu, nombre_usuario)

    if producto is None:
        print(f"El producto '{nombre_usuario}' no se encuentra en el menú.")
        return

    # Solicitar y validar la cantidad
    try:
        cantidad = int(input(f"¿Cuántas unidades de '{producto[0]}' deseas llevar?: "))
        if cantidad <= 0:
            print("La cantidad debe ser mayor a 0.")
            return
    except ValueError:
        print("Error: Debes ingresar un número entero válido para la cantidad.")
        return

    nombre, categoria, precio_base = producto
    precio_unitario_final = calcular_precio_final(producto, categoria_promo, umbral)

    subtotal_sin_descuento = precio_base * cantidad
    total_a_pagar = precio_unitario_final * cantidad

    print(f"\n--- Resumen de compra: {nombre} (x{cantidad}) ---")
    print(f"Categoría: {categoria}")
    print(f"Precio base unitario: ${precio_base:,.0f} COP")

    if precio_unitario_final < precio_base:
        ahorro_total = subtotal_sin_descuento - total_a_pagar
        print(f"¡Aplica promoción! (15% de descuento por ser de '{categoria_promo}' y superar ${umbral:,.0f} COP)")
        print(f"Precio unitario con descuento: ${precio_unitario_final:,.0f} COP")
        print(f"Ahorro total ({cantidad} und.): ${ahorro_total:,.0f} COP")
        print(f"Total a pagar: ${total_a_pagar:,.0f} COP")
    else:
        print("No aplica promoción (no cumple con la categoría objetivo o el umbral de precio).")
        print(f"Total a pagar: ${total_a_pagar:,.0f} COP")


def mostrar_menu(menu):
    """Muestra la tabla de productos disponibles."""
    print(f"{'Producto':<32} | {'Categoría':<16} | {'Precio Base':<12}")
    print("-" * 66)
    for nombre, categoria, precio_base in menu:
        print(f"{nombre:<32} | {categoria:<16} | ${precio_base:<11,.0f}")


def main():
    menu_pasteleria = [
        ["Almojábana", "Amasijos", 4500],
        ["Pastel de Gloria", "Hojaldres", 6500],
        ["Torta de Almojábana (Porción)", "Tortas", 12000],
        ["Roscón de Bocadillo", "Panadería Dulce", 5000],
        ["Torta Tres Leches (Entera)", "Tortas", 68000],
        ["Pandebono", "Amasijos", 4000],
        ["Milhoja de Arequipe", "Hojaldres", 9500],
        ["Torta Negra Envinada (Entera)", "Tortas", 75000]
    ]

    categoria_promo = "Tortas"
    umbral = 20000

    print("=== MENÚ PASTELERÍA COLOMBIANA ===")
    print(f"Promoción activa: 15% de descuento en '{categoria_promo}' mayores a ${umbral:,.0f} COP\n")
    mostrar_menu(menu_pasteleria)

    verificar_compra(menu_pasteleria, categoria_promo, umbral)


if __name__ == "__main__":
    main()