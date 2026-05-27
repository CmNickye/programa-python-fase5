# Programa: Control de horas semanales
# Autor: Katherine Nicole Cordova Moreno
# Curso: Fundamentos de Programación

def calcular_jornada(nombre, horas):
    total = sum(horas)
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"
    return total, clasificacion

# Matriz con datos [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
recursos = [
    ["Ana", 8, 9, 7, 8, 6],
    ["Luis", 10, 9, 8, 7, 9],
    ["Marta", 6, 7, 8, 6, 7],
    ["Carlos", 9, 8, 9, 8, 8]
]

print("Reporte semanal de horas trabajadas:\n")
for recurso in recursos:
    nombre = recurso[0]
    horas = recurso[1:]
    total, clasificacion = calcular_jornada(nombre, horas)
    print(f"{nombre}: {total} horas → {clasificacion}")
