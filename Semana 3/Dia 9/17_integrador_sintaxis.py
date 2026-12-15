# Integrador de sintaxis: calcular dos series, comprobarlas, graficar y guardar.
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 3, 4)
serie_a = x * 2
serie_b = x ** 2
assert serie_a.shape == x.shape == serie_b.shape
assert np.allclose(serie_a, [0, 2, 4, 6], rtol=1e-12, atol=1e-12)
assert np.allclose(serie_b, [0, 1, 4, 9], rtol=1e-12, atol=1e-12)

figura, eje = plt.subplots(figsize=(7, 4.5), layout="constrained")
eje.plot(x, serie_a, marker="o", label="y = 2x", color="#176B87")
eje.plot(x, serie_b, marker="s", linestyle="--", label="y = x²", color="#B45309")
eje.set_xlabel("Variable x [-]")
eje.set_ylabel("Variable y [-]")
eje.set_title("Series verificadas antes de graficar")
eje.legend()
eje.grid(True, alpha=0.25)

carpeta = Path(__file__).resolve().parent / "resultados"
carpeta.mkdir(exist_ok=True)
figura.savefig(carpeta / "17_integrador_sintaxis.png", dpi=160, bbox_inches="tight")
plt.show()
plt.close(figura)
print("En x=3: serie A=6 y serie B=9; diferencia B-A=3.")
# La conclusión menciona la condición comparada y una diferencia comprobable.
# La curva cuadrática se representa aquí con cuatro muestras unidas por segmentos.
