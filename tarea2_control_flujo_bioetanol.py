# ESCENARIO 4: Control de flujo en destiladora de bioetanol
# Sensor: Flujómetro electromagnético - Código refactorizado

# Restricciones del datasheet
MAX_CICLOS = 50           # máximo de iteraciones de control por lote
CAUDAL_MIN = 12.0         # L/min, límite inferior de la zona óptima
CAUDAL_MAX = 18.0         # L/min, límite superior de la zona óptima
CAUDAL_CRITICO = 25.0     # L/min, umbral de turbulencia destructiva
LECTURAS_SOSTENIDAS = 3   # lecturas seguidas > 25 L/min para descartar el lote

caudal = 8.0              # caudal inicial del lote (L/min). Prueba también con 30.0
exceso_consecutivo = 0    # contador de lecturas seguidas por encima de 25 L/min

for ciclo in range(1, MAX_CICLOS + 1):
    print(f"Ciclo {ciclo:02d} | Caudal: {caudal:5.2f} L/min | ", end="")

    # 1. Supervisión de seguridad: se evalúa primero
    if caudal > CAUDAL_CRITICO:
        exceso_consecutivo += 1
    else:
        exceso_consecutivo = 0

    if exceso_consecutivo >= LECTURAS_SOSTENIDAS:
        print("VALIDACIÓN: Lote descartado por turbulencia")
        break

    # 2. Regulación del caudal
    if caudal < CAUDAL_MIN:
        print("Ajuste: Abriendo electroválvula de entrada")
        caudal += 1.5
    elif caudal <= CAUDAL_MAX:
        print("Ajuste: Caudal de destilación en zona óptima")
        caudal += 0.1
    else:
        print("Ajuste: Cerrando compuerta por exceso de flujo")
        caudal -= 2.0

    caudal = round(caudal, 2)   # evita acumulación de error de punto flotante
else:
    print("Lote completado: se cumplieron los 50 ciclos de control sin descarte")
