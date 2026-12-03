# ESCENARIO 2: Giroscopio e inclinómetro de maquinaria pesada
# Sensor: MPU-6050 (InvenSense) - Consulta segura del mapa de registros

registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100,
    },
}

MAX_INTENTOS = 5   # control numérico del ciclo de búsqueda


def buscar_registro(consulta):
    """Busca por dirección hexadecimal (0x3B) o por nombre (PWR_MGMT_1)."""
    consulta = consulta.strip()
    if consulta.lower().startswith("0x"):
        try:
            clave = f"0x{int(consulta, 16):02X}"   # normaliza 0x3b -> 0x3B
        except ValueError:
            return None, None
        return clave, registro_mpu.get(clave)
    for direccion, datos in registro_mpu.items():
        if datos.get("register_name", "").upper() == consulta.upper():
            return direccion, datos
    return None, None


print("=== CONSULTA DE REGISTROS MPU-6050 ===")
print("Registros disponibles:", ", ".join(registro_mpu.keys()))

for intento in range(1, MAX_INTENTOS + 1):
    consulta = input(
        f"\n[{intento}/{MAX_INTENTOS}] Dirección o nombre (o 'salir'): "
    )
    if consulta.strip().lower() == "salir":
        print("Consulta finalizada por el usuario.")
        break

    direccion, datos = buscar_registro(consulta)
    if datos is None:
        print(f"ERROR CONTROLADO: '{consulta}' no existe "
              "en el mapa del MPU-6050.")
        continue

    print(f"Registro {direccion}")
    print(f"  Nombre        : {datos.get('register_name', 'No definido')}")
    print(f"  Máscara de bits: 0x{datos.get('bit_mask', 0):02X}")
    print(f"  Muestreo      : {datos.get('sampling_rate', 'No definido')} Hz")
else:
    print("\nSe alcanzó el límite de consultas. Programa finalizado.")
