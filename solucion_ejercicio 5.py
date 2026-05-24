# Matriz con los datos de los empleados
# Formato:
# [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

recursos = [
    ["Damian", 8, 3, 8, 8, 9],
    ["Rodrigo", 7, 7, 7, 7, 7],
    ["Esteban", 10, 9, 5, 9, 10],
    
    ["Junior", 6, 4, 6, 6, 6]
]

# Función para calcular horas y clasificar jornada
def calcular_horas(horas):
    
    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total, clasificacion


# Título del reporte
print("===== REPORTE DE HORAS SEMANALES =====\n")


# Recorrer la matriz
for recurso in recursos:

    nombre = recurso[0]

    horas = recurso[1:]

    total_horas, clasificacion = calcular_horas(horas)

    print("Nombre:", nombre)
    print("Total de horas:", total_horas)
    print("Clasificación:", clasificacion)
    print("-----------------------------------")