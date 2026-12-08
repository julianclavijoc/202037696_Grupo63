
# TAREA 4 - LENGUAJES INTERPRETADOS
# ESCENARIO 5: CONTROL DE POSICIONAMIENTO
# DE SERVOMOTORES EN BRAZOS ROBOTICOS

import timeit


# Lecturas simuladas de los servomotores
angulos_eje_robot = [45.5, 90.2, 12.3, 179.9] * 4000


def procesar_coordenadas_servo(angulos):
    """
    Convierte los angulos decimales de los
    servomotores a numeros enteros.
    """

    angulos_enteros = [
        int(angulo) for angulo in angulos
    ]

    return angulos_enteros


# Medicion del tiempo de ejecucion
tiempo_inicio = timeit.default_timer()

resultado_optimizado = procesar_coordenadas_servo(
    angulos_eje_robot
)

tiempo_final = timeit.default_timer()

tiempo_ejecucion = (
    tiempo_final - tiempo_inicio
) * 1000


# Mostrar resultados
print("PROCESAMIENTO OPTIMIZADO")
print("------------------------")
print("Cantidad de lecturas:", len(resultado_optimizado))
print("Primeros 8 resultados:", resultado_optimizado[:8])
print(f"Tiempo de ejecucion: {tiempo_ejecucion:.6f} ms")
