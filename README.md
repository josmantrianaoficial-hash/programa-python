# Fase 5 – Evaluación Final POA · Problema 2

**Universidad Nacional Abierta y a Distancia (UNAD)** · Escuela ECBTI · Ingeniería de Sistemas
**Curso:** Fundamentos de Programación (213022) · **Grupo:** 213022_389
**Estudiante:** Josman Andrés Triana Chinchilla

## Descripción

Programa en Python que gestiona el menú de un restaurante almacenado en una matriz con el formato
`[Nombre del producto, Categoría, Precio base]` y aplica una promoción del **15 %** a los productos que cumplan
**ambas** condiciones:

1. Pertenecen a la categoría objetivo (`"Platos fuertes"`).
2. Su precio base es **mayor** al umbral establecido (`$20.000`).

Si no se cumplen las dos condiciones, el producto conserva su precio base.

## Conceptos aplicados

- Matriz (lista de listas) con 8 productos de 4 categorías.
- Función `calcular_precio_final(...)` con retorno de valor.
- Estructura repetitiva `for` para recorrer la matriz.
- Estructuras condicionales con operador lógico `and`.
- Constantes para los parámetros de la regla de negocio.

## Cómo ejecutarlo

Requiere Python 3.8 o superior (no usa librerías externas).

```bash
python problema2_menu_restaurante.py
```

## Ejemplo de salida

```
==========================================================================
MENÚ DEL RESTAURANTE - PROMOCIÓN DEL 15 % EN 'PLATOS FUERTES'
Condición: categoría 'Platos fuertes' y precio base mayor a $20.000
==========================================================================
Producto                  Precio base   Precio final   Estado
--------------------------------------------------------------------------
Bandeja paisa                 $32.000        $27.200   Promoción -15 %
Sancocho de gallina           $28.000        $23.800   Promoción -15 %
Lomo de cerdo                 $26.000        $22.100   Promoción -15 %
Pechuga a la plancha          $20.000        $20.000   Sin promoción
Arroz con pollo               $18.000        $18.000   Sin promoción
Sopa de verduras              $12.000        $12.000   Sin promoción
Limonada de coco               $8.500         $8.500   Sin promoción
Combo familiar                $45.000        $45.000   Sin promoción
--------------------------------------------------------------------------
Productos con promoción: 3 de 8
Ahorro total otorgado:   $12.900
```

## Estructura del repositorio

```
programa-python/
├── problema2_menu_restaurante.py
└── README.md
```
