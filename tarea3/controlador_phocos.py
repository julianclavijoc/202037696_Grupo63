
# TAREA 3 - LENGUAJES INTERPRETADOS
# ESCENARIO 5: CONTROLADOR PHOCOS MPPT
# Consulta dinamica de diccionarios anidados


mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False
    }
}


def consultar_registro(consulta):
    """Consulta los registros del controlador Phocos."""

    consulta = consulta.strip().upper()

    for direccion, datos in mppt_phocos.items():
        origen = datos.get("hardware_source", "")

        if consulta == direccion or consulta == origen:
            print("\nREGISTRO ENCONTRADO")
            print("------------------------------")
            print("Direccion:", direccion)
            print("Origen:", origen)
            print("Limite maximo:", datos.get("max_safe_value"))
            print("Bandera del sistema:", datos.get("system_flag"))
            return True

    print("\nNo se encontro el registro solicitado.")
    return False


# Programa principal
if __name__ == "__main__":

    intentos = 0
    max_intentos = 3

    print("SISTEMA DE CONSULTA PHOCOS MPPT")

    while intentos < max_intentos:
        consulta = input(
            "\nIngrese direccion hexadecimal o nombre del registro: "
        )

        if not consulta.strip():
            print("Debe ingresar un dato valido.")
            intentos += 1
            continue

        consultar_registro(consulta)
        intentos += 1

        print("Consultas realizadas:", intentos, "/", max_intentos)

    print("\nPrograma finalizado.")
