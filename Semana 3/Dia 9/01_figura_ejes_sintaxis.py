# Tema: construir una figura, sus ejes y una primera gráfica de líneas.
import matplotlib.pyplot as plt

x = [0, 1, 2, 3]
y = [0, 1, 4, 9]

# Figure es el lienzo completo; Axes es la región donde se dibujan los datos.
# figsize expresa ancho y alto en pulgadas, no en píxeles.
figura, eje = plt.subplots(figsize=(7, 4), layout="constrained")
eje.plot(x, y, marker="o", label="Serie de ejemplo")
eje.set_xlabel("Variable x [-]")
eje.set_ylabel("Variable y [-]")
eje.set_title("Primera gráfica")
eje.legend()

# x e y deben tener la misma cantidad de elementos.
# plot une los puntos en el orden recibido; no ordena ni ajusta un modelo.
plt.show()  # En una sesión de escritorio, abre la figura para inspeccionarla.
plt.close(figura)

# Cierra la ventana para que el programa termine si show está bloqueando.
# Prueba: cambia un valor de y y localiza el punto que se mueve.
