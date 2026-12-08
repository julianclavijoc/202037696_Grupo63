
# TAREA 2 - LENGUAJES INTERPRETADOS
# ESCENARIO 5: CONTROL DE BANCO DE BATERIAS
# Sensor INA219 - Sistema de 24 V


def evaluar_bateria(voltaje):
    """Evalua el voltaje del banco de baterias."""

    if voltaje > 30:
        return "PELIGRO: Sobretension extrema."

    elif voltaje < 21:
        return "Desconexion de carga por descarga."

    elif 21 <= voltaje <= 27.5:
        return "Sistema operativo en flotacion."

    else:
        return "Disipador termico activado."


lecturas_bateria = [20.5, 24.0, 28.0, 30.5]

print("SISTEMA DE PROTECCION DE BATERIAS")

for indice, voltaje in enumerate(lecturas_bateria, start=1):
    print(f"\nLectura {indice}: {voltaje} V")
    print(evaluar_bateria(voltaje))

    if voltaje > 30:
        print("Sistema detenido por seguridad.")
        break
