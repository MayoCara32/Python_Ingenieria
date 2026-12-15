# Tema: elegir entre una línea y puntos independientes.
import numpy as np
import matplotlib.pyplot as plt

x_modelo = np.linspace(0, 3, 61)
y_modelo = x_modelo ** 2
x_datos = np.array([0, 1, 2, 3], dtype=float)
y_datos = np.array([0.1, 0.9, 4.2, 8.8], dtype=float)

figura, eje = plt.subplots(figsize=(7, 4), layout="constrained")
eje.plot(x_modelo, y_modelo, color="#176B87", label="Relación y = x²")
eje.scatter(x_datos, y_datos, color="#B45309", marker="s", s=50,
            label="Datos de ejemplo", zorder=3)
eje.set_xlabel("Variable x [-]")
eje.set_ylabel("Variable y [-]")
eje.set_title("Una relación continua y puntos discretos")
eje.legend()
eje.grid(True, alpha=0.25)
plt.show()
plt.close(figura)

# scatter no conecta las observaciones; s controla el área del marcador.
# Los 61 puntos del modelo hacen visible su curvatura, no añaden mediciones.
# Una línea entre observaciones no demuestra que la relación sea lineal.
