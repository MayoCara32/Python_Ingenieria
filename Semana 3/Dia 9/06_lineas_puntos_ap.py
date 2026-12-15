# Problema: comparar una curva de potencia ideal con capturas simuladas.
# Resistencia de 12 ohmios: P = V²/R. Las capturas son datos didácticos.
# No se realiza un ajuste ni se atribuye incertidumbre a estas diferencias.
import numpy as np
import matplotlib.pyplot as plt

voltaje_modelo_v = np.linspace(0, 12, 121)
potencia_modelo_w = voltaje_modelo_v ** 2 / 12.0
voltaje_captura_v = np.array([0, 3, 6, 9, 12], dtype=float)
potencia_captura_w = np.array([0.0, 0.80, 2.90, 6.80, 11.90])

figura, eje = plt.subplots(figsize=(7, 4), layout="constrained")
eje.plot(voltaje_modelo_v, potencia_modelo_w, color="#176B87", label="Modelo ideal")
eje.scatter(voltaje_captura_v, potencia_captura_w, color="#B45309",
            label="Capturas simuladas", zorder=3)
eje.set_xlabel("Voltaje [V]")
eje.set_ylabel("Potencia [W]")
eje.set_title("Potencia disipada: modelo y capturas simuladas")
eje.grid(True, alpha=0.25)
eje.legend()
plt.show()
plt.close(figura)

diferencia_w = potencia_captura_w - voltaje_captura_v ** 2 / 12.0
print("Diferencias captura - modelo en W:", diferencia_w)
# La gráfica sugiere cercanía; los números permiten cuantificar las diferencias.
