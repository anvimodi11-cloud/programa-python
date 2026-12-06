# Problema 1: Clasificación del compromiso de sesiones
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA

# Matriz de sesiones:
# [ID del cliente, duración en segundos, número de clics]

sesiones = [
    [101, 220, 12],
    [102, 45, 5],
    [103, 120, 6],
    [104, 200, 4],
    [105, 50, 2]
]


def clasificar_compromiso(duracion, clics):
    """
    Clasifica el nivel de compromiso de una sesión.
    """

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Informe de resultados
print("========================================")
print(" INFORME DE COMPROMISO DE SESIONES")
print("========================================")
print("ID del cliente | Nivel de compromiso")
print("----------------------------------------")

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print(f"{id_cliente}             | {clasificacion}")

print("----------------------------------------")
print("Proceso finalizado.")