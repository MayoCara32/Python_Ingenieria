# Problema: representar la corriente de una resistencia ideal de 12 ohmios.
# Ley de Ohm: I = V/R. Fuente continua, resistencia constante y sin calentamiento.
import numpy as np
import matplotlib.pyplot as plt

voltaje_v = np.array([0, 3, 6, 9, 12], dtype=float)
resistencia_ohm = 12.0
corriente_a = voltaje_v / resistencia_ohm

figura, eje = plt.subplots(figsize=(7, 4), layout="constrained")
eje.plot(voltaje_v, corriente_a, marker="o", label="R = 12 Ω")
eje.set_xlabel("Voltaje [V]")
eje.set_ylabel("Corriente [A]")
eje.set_title("Respuesta óhmica ideal")
eje.legend()
plt.show()
plt.close(figura)

print(f"A 12 V: corriente = {corriente_a[-1]:.2f} A.")
# Resultado: 0, 0.25, 0.50, 0.75 y 1 A. La recta pasa por el origen.
# Los puntos son cálculos del modelo, no mediciones de un circuito real.
