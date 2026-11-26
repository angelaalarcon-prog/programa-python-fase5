# Fase 5 - Evaluacion Final POA
# Problema 3: Control de inventario y reabastecimiento
# Curso: Fundamentos de Programacion - Codigo 213022_991
 
# Matriz: [Codigo, Nombre, Stock actual, Stock minimo requerido]
inventario = [
    ["A001", "Cuaderno", 12, 20],
    ["A002", "Lapicero", 50, 30],
    ["A003", "Carpeta", 8, 15],
    ["A004", "Resma de papel", 25, 25],
    ["A005", "Borrador", 5, 12],
    ["A006", "Marcador", 18, 10]
]
 
def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Calcula cuantas unidades se deben solicitar."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0
 
def mostrar_reabastecimiento(matriz):
    """Muestra el nombre del articulo y la cantidad que debe solicitarse."""
    print("\nREPORTE DE REABASTECIMIENTO")
    print("-" * 55)
    print(f'{"Articulo":<20} {"Stock actual":>12} {"Stock minimo":>13} {"Pedir":>8}')
    print("-" * 55)
 
    for articulo in matriz:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
 
        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<20} {stock_actual:>12} {stock_minimo:>13} {cantidad:>8}")
 
        if cantidad > 0:
            print(f"  -> Solicitar {cantidad} unidad(es) de {nombre} (codigo {codigo}).")
 
    print("-" * 55)
    print("Proceso finalizado.")
 
# Programa principal
mostrar_reabastecimiento(inventario)
