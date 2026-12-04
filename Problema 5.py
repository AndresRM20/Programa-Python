
empleados = [
    ["Juan", 8, 7, 8, 6, 5],
    ["Ana", 7, 8, 6, 7, 8],
    ["Luis", 9, 6, 7, 9, 10],
    ["Carlos", 9, 9, 8, 7, 7]
]


def calcular_jornada_trabajada(empleados):
    for empleado in empleados:
        nombre = empleado[0]
        horas_trabajadas = sum(empleado[1:])
        if horas_trabajadas > 40:
            jornada = "Sobretiempo"
        else:
            jornada = "Horario estandar"
        print(f"{nombre} | {horas_trabajadas} horas | {jornada}")

calcular_jornada_trabajada(empleados)