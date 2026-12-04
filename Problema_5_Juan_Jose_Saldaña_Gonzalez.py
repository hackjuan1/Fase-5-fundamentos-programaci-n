# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programacion
# Estudiante: Juan Jose Saldaña Gonzalez
# Fase 5 - Problema 5
# Calculo de horas semanales y clasificacion laboral

# Matriz de trabajadores y horas de lunes a viernes
trabajadores = [
    ["Carlos", 8, 8, 8, 8, 8],
    ["María", 9, 9, 9, 9, 9],
    ["Andrés", 8, 7, 8, 7, 8],
    ["Laura", 8, 9, 8, 9, 8]
]

# Funcion para calcular y clasificar la jornada laboral
def calcular_jornada(horas):
    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion

# Presentacion de los resultados
print("INFORME DE HORAS SEMANALES")
print("-" * 45)

# Recorrido de la matriz
for trabajador in trabajadores:
    nombre = trabajador[0]
    horas = trabajador[1:]
    total, clasificacion = calcular_jornada(horas)

    print("Trabajador:", nombre)
    print("Total de horas:", total)
    print("Clasificación:", clasificacion)
    print("-" * 45)
