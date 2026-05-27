
"""
Nombre: Nayelis Yulieth Ramos Perez
Fecha: 25 de mayo de 2026
Descripción: Programa desarrollado para auditar el inventario de una empresa.
             Utiliza una función modular para comparar el stock actual con el 
             stock mínimo requerido y calcular automáticamente las cantidades 
             necesarias para el reabastecimiento.
"""

# Definición de la matriz de datos [ID, Nombre, Stock Actual, Stock Mínimo]
inventario = [
    [101, "Teclado", 5, 15],
    [102, "Mouse", 12, 10],
    [103, "Monitor", 2, 8],
    [104, "Cable HDMI", 20, 20],
    [105, "Memoria RAM", 3, 10]
]

# Módulo (función) solicitado para determinar cantidad a pedir
def calcular_cantidad_a_pedir(actual, minimo):
    if actual < minimo:
        return minimo - actual
    else:
        return 0

# Procesamiento y Salida de datos
print("--- Informe de Auditoría de Inventario ---")
for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    
    cantidad_pedido = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
    
    print(f"Artículo: {nombre} | Cantidad a solicitar: {cantidad_pedido}")

