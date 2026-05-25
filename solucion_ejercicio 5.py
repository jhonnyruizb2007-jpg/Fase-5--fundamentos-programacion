# --------------------------------------------------
# Fase 5 - Evaluación Final POA
# Curso: Fundamentos de Programación-1034
# Programa: Ingeniería de Sistemas
# Jhonnier Alejandro Ruiz Bohorquez
# Universidad Nacional Abierta y a Distancia
# --------------------------------------------------

# Matriz con los datos de los recursos
# Formato:
# [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

recursos = [
    ["Damian", 8, 8, 8, 8, 9],
    ["Rodrigo", 7, 7, 7, 7, 7],
    ["Esteban", 10, 9, 8, 9, 10],
    ["Junior", 6, 4, 6, 6, 6]
]

# Función para calcular el total de horas
# y clasificar la jornada laboral

def calcular_horas(horas):

    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total, clasificacion


# Título del reporte
print("=" * 40)
print("REPORTE DE HORAS SEMANALES")
print("=" * 40)

# Recorrer la matriz

for recurso in recursos:

    nombre = recurso[0]

    horas = recurso[1:]

    total_horas, clasificacion = calcular_horas(horas)

    print("Nombre:", nombre)
    print("Total de horas:", total_horas)
    print("Clasificación:", clasificacion)
    print("-" * 40)