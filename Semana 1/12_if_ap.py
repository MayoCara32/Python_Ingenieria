# Problema: avisar si la temperatura registrada supera 75 °C.
# El límite es un dato didáctico definido para este reporte.
temperatura_c = 50
limite_c = 75.0

if temperatura_c > limite_c:
    print("Aviso: temperatura por encima del límite")

print(f"Temperatura registrada: {temperatura_c:.1f} °C")