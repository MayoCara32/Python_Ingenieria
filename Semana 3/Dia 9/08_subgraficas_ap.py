# Problema: mostrar corriente y potencia para dos resistencias ideales.
# Cada panel compara la misma magnitud; no se mezclan amperios con watts.
import numpy as np
import matplotlib.pyplot as plt

voltaje_v = np.linspace(0, 12, 121)
figura, ejes = plt.subplots(1, 2, figsize=(11, 4.5), sharex=True, layout="constrained")

for resistencia, color, estilo in [(12.0, "#176B87", "-"), (24.0, "#B45309", "--")]:
    corriente_a = voltaje_v / resistencia
    potencia_w = voltaje_v * corriente_a
    etiqueta = f"R = {resistencia:.0f} Ω"
    ejes[0].plot(voltaje_v, corriente_a, color=color, linestyle=estilo, label=etiqueta)
    ejes[1].plot(voltaje_v, potencia_w, color=color, linestyle=estilo, label=etiqueta)

ejes[0].set_ylabel("Corriente [A]")
ejes[1].set_ylabel("Potencia [W]")
ejes[0].set_title("Respuesta de corriente")
ejes[1].set_title("Disipación de potencia")
for eje in ejes:
    eje.set_xlabel("Voltaje [V]")
    eje.set_xlim(0, 12)
    eje.grid(True, alpha=0.25)
    eje.legend()

figura.suptitle("Comparación de escenarios: resistencias ideales")
plt.show()
plt.close(figura)
# A 12 V, las potencias son 12 W y 6 W. La potencia crece cuadráticamente con V.
