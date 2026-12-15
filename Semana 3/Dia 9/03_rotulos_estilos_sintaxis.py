# Tema: identificar series mediante títulos, unidades, colores y leyenda.
import matplotlib.pyplot as plt

x = [0, 1, 2, 3]
serie_a = [0, 1, 2, 3]
serie_b = [0, 2, 4, 6]

figura, eje = plt.subplots(figsize=(7, 4), layout="constrained")
eje.plot(x, serie_a, color="#176B87", marker="o", linestyle="-", label="Serie A")
eje.plot(x, serie_b, color="#B45309", marker="s", linestyle="--", label="Serie B")
eje.set_title("Dos series identificables")
eje.set_xlabel("Variable independiente [-]")
eje.set_ylabel("Variable dependiente [-]")
eje.legend(loc="upper left")  # label identifica cada serie en la leyenda.
eje.grid(True, alpha=0.25)
eje.set_xlim(0, 3)
eje.set_ylim(0, 6.5)

# Colores, marcadores y trazos distintos ayudan a distinguir las series.
# Los límites se eligen para incluir los datos, no para ocultar diferencias.
# [-] indica una variable adimensional; sustituye por la unidad pertinente.
plt.show()
plt.close(figura)
# Prueba: retira label y observa por qué una leyenda necesita nombres de series.
