# Problema: comprobar una serie de corrientes y potencias de la resistencia de 12 Ω.
# Se contrastan los arreglos calculados con cinco resultados manuales.
import numpy as np

voltaje_v = np.array([0, 3, 6, 9, 12], dtype=float)
corriente_a = voltaje_v / 12.0
potencia_w = voltaje_v * corriente_a
corriente_referencia_a = np.array([0, 0.25, 0.50, 0.75, 1.0])
potencia_referencia_w = np.array([0, 0.75, 3.0, 6.75, 12.0])

assert corriente_a.shape == corriente_referencia_a.shape
assert potencia_w.shape == potencia_referencia_w.shape
assert np.allclose(corriente_a, corriente_referencia_a, rtol=1e-12, atol=1e-12)
assert np.allclose(potencia_w, potencia_referencia_w, rtol=1e-12, atol=1e-12)

# Una segunda fórmula permite detectar errores en el cálculo de potencia.
assert np.allclose(potencia_w, voltaje_v ** 2 / 12, rtol=1e-12, atol=1e-12)
print("Cinco corrientes y cinco potencias coinciden con la referencia.")
print("Potencias verificadas en W:", potencia_w)
# Las tolerancias corresponden a redondeo de cálculo, no a precisión de sensores.
