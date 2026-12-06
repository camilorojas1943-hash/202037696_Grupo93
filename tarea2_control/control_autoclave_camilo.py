
# ============================================
# ESCENARIO 1
# CONTROL DE TEMPERATURA EN AUTOCLAVE
# SENSOR MAX31855
# ============================================

# Temperatura inicial de la simulacion
temperatura = 110.0

# Estado del sistema
sistema_activo = True

# Control de iteraciones
ciclo = 0
max_ciclos = 20

# Simulacion del sistema
while sistema_activo and ciclo < max_ciclos:

    ciclo += 1

    print("\n------------------------------")
    print("Ciclo:", ciclo)
    print("Temperatura:", temperatura, "°C")

    # Parada critica de seguridad
    if temperatura > 130:

        print("ALERTA CRITICA: Parada de emergencia")
        sistema_activo = False

    # Enfriamiento
    elif temperatura > 121:

        print("Estado: Enfriamiento activo")
        temperatura -= 3

    # Zona estable de esterilizacion
    elif temperatura >= 115 and temperatura <= 121:

        print("Estado: Fase estable de esterilizacion")
        temperatura += 1

    # Calentamiento
    else:

        print("Estado: Calentando autoclave")
        temperatura += 2


# Mensaje final
print("\n================================")
print("SIMULACION FINALIZADA")
print("Ciclos ejecutados:", ciclo)
print("Temperatura final:", temperatura, "°C")
print("================================")
