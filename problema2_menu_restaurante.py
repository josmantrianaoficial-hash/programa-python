"""
Universidad Nacional Abierta y a Distancia - UNAD
Escuela de Ciencias Básicas, Tecnología e Ingeniería - ECBTI
Programa: Ingeniería de Sistemas
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA

Problema 2: Promoción en el menú de un restaurante

Estudiante: Josman Andrés Triana Chinchilla
Grupo: 213022_389

Descripción:
    El menú de un restaurante se almacena en una matriz con el formato
    [Nombre del producto, Categoría, Precio base]. El programa aplica un
    15 % de descuento a los productos que pertenecen a una categoría
    objetivo y cuyo precio base es MAYOR a un umbral establecido. Si no
    se cumplen las dos condiciones, se conserva el precio base.
"""

# ---------------------------------------------------------------------------
# Parámetros de la regla de negocio (definidos previamente)
# ---------------------------------------------------------------------------
CATEGORIA_OBJETIVO = "Platos fuertes"   # categoría que recibe la promoción
UMBRAL_PRECIO = 20000                   # el precio base debe ser MAYOR a este valor
PORCENTAJE_DESCUENTO = 15               # porcentaje de descuento (15 %)

# ---------------------------------------------------------------------------
# Datos iniciales: matriz del menú
# Cada fila: [Nombre del producto, Categoría, Precio base (COP)]
# ---------------------------------------------------------------------------
menu = [
    ["Bandeja paisa",        "Platos fuertes", 32000],
    ["Sancocho de gallina",  "Platos fuertes", 28000],
    ["Lomo de cerdo",        "Platos fuertes", 26000],
    ["Pechuga a la plancha", "Platos fuertes", 20000],  # igual al umbral: no aplica
    ["Arroz con pollo",      "Platos fuertes", 18000],  # por debajo del umbral
    ["Sopa de verduras",     "Entradas",       12000],
    ["Limonada de coco",     "Bebidas",         8500],
    ["Combo familiar",       "Combos",         45000],  # categoría distinta: no aplica
]


# ---------------------------------------------------------------------------
# Módulos (funciones)
# ---------------------------------------------------------------------------
def calcular_precio_final(categoria, precio_base, categoria_objetivo,
                          umbral, porcentaje_descuento):
    """Devuelve el precio final de un producto.

    Aplica el descuento solo si la categoría es la categoría objetivo Y el
    precio base es mayor al umbral. En cualquier otro caso devuelve el
    precio base sin cambios.
    """
    if categoria == categoria_objetivo and precio_base > umbral:
        descuento = precio_base * porcentaje_descuento / 100
        return precio_base - descuento
    return precio_base


def formato_pesos(valor):
    """Devuelve un valor como texto en pesos colombianos. Ej.: $27.200"""
    return "$" + f"{valor:,.0f}".replace(",", ".")


# ---------------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------------
def main():
    total_promociones = 0   # contador de productos con descuento
    ahorro_total = 0        # suma de los descuentos otorgados

    print("=" * 74)
    print("MENÚ DEL RESTAURANTE - PROMOCIÓN DEL "
          f"{PORCENTAJE_DESCUENTO} % EN '{CATEGORIA_OBJETIVO.upper()}'")
    print(f"Condición: categoría '{CATEGORIA_OBJETIVO}' y precio base "
          f"mayor a {formato_pesos(UMBRAL_PRECIO)}")
    print("=" * 74)
    print(f"{'Producto':<24}{'Precio base':>13}{'Precio final':>15}   Estado")
    print("-" * 74)

    # Se recorre cada fila (producto) de la matriz
    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(
            categoria, precio_base, CATEGORIA_OBJETIVO,
            UMBRAL_PRECIO, PORCENTAJE_DESCUENTO
        )

        # Si el precio cambió, el producto recibió la promoción
        if precio_final < precio_base:
            estado = f"Promoción -{PORCENTAJE_DESCUENTO} %"
            total_promociones += 1
            ahorro_total += precio_base - precio_final
        else:
            estado = "Sin promoción"

        print(f"{nombre:<24}{formato_pesos(precio_base):>13}"
              f"{formato_pesos(precio_final):>15}   {estado}")

    print("-" * 74)
    print(f"Productos con promoción: {total_promociones} de {len(menu)}")
    print(f"Ahorro total otorgado:   {formato_pesos(ahorro_total)}")


if __name__ == "__main__":
    main()
