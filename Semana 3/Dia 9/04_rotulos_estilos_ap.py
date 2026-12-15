# Problema: comparar corrientes de resistencias ideales de 12 y 24 ohmios.
# Se aplica el mismo voltaje por separado a cada resistencia.
import numpy as np
import matplotlib.pyplot as plt

voltaje_v = np.linspace(0, 12, 5)
corriente_12_a = voltaje_v / 12.0
corriente_24_a = voltaje_v / 24.0

figura, eje = plt.subplots(figsize=(7, 4), layout="constrained")
eje.plot(voltaje_v, corriente_12_a, color="#176B87", marker="o", label="12 Ω")
eje.plot(voltaje_v, corriente_24_a, color="#B45309", marker="s",
         linestyle="--", label="24 Ω")
eje.set_title("Corriente en dos escenarios óhmicos")
eje.set_xlabel("Voltaje [V]")
eje.set_ylabel("Corriente [A]")
eje.set_xlim(0, 12)
eje.set_ylim(0, 1.1)
eje.grid(True, alpha=0.25)
eje.legend(title="Resistencia")
plt.show()
plt.close(figura)

print("A 12 V: 12 Ω conduce 1.00 A; 24 Ω conduce 0.50 A.")
# La misma escala permite comparar directamente la respuesta de ambos escenarios.
