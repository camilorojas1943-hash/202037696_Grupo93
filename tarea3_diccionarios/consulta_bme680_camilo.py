
# ============================================
# TAREA 3
# DICCIONARIO DE REGISTROS DEL SENSOR BME680
# ============================================

# Diccionario principal con los registros
mapa_bme680 = {
    "0x60": {
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

# Nombres descriptivos de los registros
nombres_registro = {
    "configuracion de filtro": "0x60",
    "configuración de filtro": "0x60",
    "control de gas": "0x61",
    "datos de humedad": "0x62"
}

# Numero maximo de intentos
MAX_INTENTOS = 3

# Consulta de registros
for intento in range(MAX_INTENTOS):

    consulta = input(
        "Ingrese direccion (0x60, 0x61, 0x62) "
        "o nombre del registro: "
    ).strip().lower()

    direccion = nombres_registro.get(consulta, consulta)
    datos = mapa_bme680.get(direccion)

    if datos is not None:

        print("\nRegistro:", direccion)

        for parametro, valor in datos.items():
            print(f"{parametro}: {valor}")

        break

    else:

        restantes = MAX_INTENTOS - intento - 1

        if restantes > 0:
            print(
                f"Consulta no valida. "
                f"Intentos restantes: {restantes}"
            )
        else:
            print(
                "Se alcanzo el maximo de intentos. "
                "Programa finalizado."
            )
