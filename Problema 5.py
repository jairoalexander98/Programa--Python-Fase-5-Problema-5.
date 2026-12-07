# =====================================================
# Problema 5 - Horas trabajadas por equipo
# Estudiante: Jairo Alexander Pazmiño Morales
# UNAD - Evaluación Final POA - Fase 5
# Lenguaje: Python
# =====================================================

# Matriz: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
matriz = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Luis", 9, 9, 8, 9, 9],
    ["María", 7, 8, 7, 8, 6],
    ["Carlos", 10, 9, 10, 8, 9],
]

def clasificar_jornada(total):
    """Clasifica la jornada según el total de horas semanales."""
    if total > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"

def calcular_total_horas(fila):
    """Suma las horas de Lunes a Viernes, sin contar el nombre."""
    return sum(fila[1:])

def mostrar_resultados(matriz):
    """Recorre la matriz, calcula total y muestra nombre, total y clasificación."""
    print("=== HORAS TRABAJADAS POR EQUIPO ===")
    print("-----------------------------------")
    for fila in matriz:
        nombre = fila[0]
        total = calcular_total_horas(fila)
        clasificacion = clasificar_jornada(total)
        print(f"Recurso: {nombre} | Total semanal: {total} horas | Jornada: {clasificacion}")

# Programa principal
mostrar_resultados(matriz)
