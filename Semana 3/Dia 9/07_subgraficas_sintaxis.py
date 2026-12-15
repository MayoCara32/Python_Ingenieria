# Tema: organizar dos regiones de dibujo sin mezclar escalas de variables.
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 3, 31)
figura, ejes = plt.subplots(1, 2, figsize=(10, 4), sharex=True, layout="constrained")
ejes[0].plot(x, x, label="y = x", color="#176B87")
ejes[1].plot(x, x ** 2, label="z = x²", color="#B45309")
ejes[0].set_ylabel("Variable y [-]")
ejes[1].set_ylabel("Variable z [-]")
ejes[0].set_title("Relación lineal")
ejes[1].set_title("Relación cuadrática")

for eje in ejes:
    eje.set_xlabel("Variable x [-]")
    eje.grid(True, alpha=0.25)
    eje.legend()
figura.suptitle("Una figura con dos paneles")
plt.show()
plt.close(figura)

# subplots(1, 2) crea una fila y dos columnas; ejes contiene ambos Axes.
# sharex comparte la escala horizontal. No compartimos y porque son variables
# diferentes. constrained organiza el espacio para títulos y etiquetas.
