# =====================================================================#
# UNAD - Universidad Nacional Abierta y a Distancia
# Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
# Curso: Fundamentos de Programación 
# Nombre del estudiante: Cristian David Ballesteros Bolívar
# Código: 213022
# Grupo: 452
# Programa: Ingeniería de Telecomunicaciones
# Fase 5
# Problema 3
# Código fuente: Autoría propia
#contexto de los 6 productos que me invente: un alamcen exclusivo de comida para avestruces
# =====================================================================#

def calcular_cantidad_pedir(actual, minimo):   
        """Calcula cuánto pedir restando el stock actual del mínimo."""
        if actual < minimo:
           return minimo - actual
        return 0


inventario = [
    ["001", "concentrado para aveztruz 1kg", 15, 30],
    ["002", "Aceite Para soya aveztruz 1L", 40, 25],
    ["003", "trigo molido para aveztruz 1kg", 8, 20],
    ["004", "suplemento mineral para aveztruz 500g", 12, 12],
    ["005", "alfa para avestruz 1L", 5, 25],
    ["006", "Pasto seco para avestruz 250g", 50, 30],
]


contador = 0
informe = []
posicion = 0
while posicion < len(inventario):
    codigo = inventario[posicion][0]
    nombre = inventario[posicion][1]
    actual = inventario[posicion][2]
    minimo = inventario[posicion][3]
    if actual < minimo:
        pedir = calcular_cantidad_pedir(actual, minimo)
        necesita = "Sí"
        contador = contador + 1
    else:
        pedir = 0
        necesita = "No"
    informe.append(f"{codigo:<9}{nombre:<40}{actual:<8}{minimo:<8}{pedir:<7}{necesita}")
    posicion = posicion + 1

print("=" * 80)
print("      INFORME DE CONTROL DE INVENTARIO Y REABASTECIMIENTO PARA AVESTRUCES ")
print("=" * 80)
print(f"{'CÓDIGO':<9}{'NOMBRE DEL ARTÍCULO':<40}{'ACTUAL':<8}{'MÍNIMO':<8}{'PEDIR':<7}NECESITA")
print("-" * 80)
for linea in informe:
    print(linea)
print("-" * 80)
print("RESUMEN DEL REPORTE:")
print("Artículos que requieren pedido:", contador)
print("=" * 80)

print("\n¡HA UILIZADO EL PROGRMA  DE COMIDA PARA AVESTRUCES GRACIAS...!")