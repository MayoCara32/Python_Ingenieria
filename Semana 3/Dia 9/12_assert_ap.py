# Problema: verificar el cálculo de corriente y potencia con valores manuales.
# Resistencia ideal: I=V/R y P=V*I. Entradas de ejemplo finitas.
import math


def calcular_resistencia(voltaje_v, resistencia_ohm):
    # Estas validaciones siguen activas aunque se ejecute Python con -O.
    if not math.isfinite(voltaje_v) or voltaje_v < 0:
        raise ValueError("El voltaje debe ser finito y no negativo.")
    if not math.isfinite(resistencia_ohm) or resistencia_ohm <= 0:
        raise ValueError("La resistencia debe ser finita y positiva.")
    corriente_a = voltaje_v / resistencia_ohm
    potencia_w = voltaje_v * corriente_a
    return corriente_a, potencia_w


corriente_a, potencia_w = calcular_resistencia(12.0, 12.0)
assert corriente_a == 1.0, "12 V / 12 Ω debe dar 1 A."
assert potencia_w == 12.0, "12 V * 1 A debe dar 12 W."
assert calcular_resistencia(0.0, 12.0) == (0.0, 0.0), "A 0 V no hay corriente ni potencia."

print(f"Referencia comprobada: {corriente_a:.2f} A y {potencia_w:.2f} W.")
# Estos valores tienen representación exacta; para decimales generales se
# necesitan tolerancias, como se muestra en 13 y 14.
