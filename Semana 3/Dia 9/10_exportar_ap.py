# Problema: preparar una gráfica de potencia para un informe técnico.
# Comparamos resistencias ideales de 12 y 24 ohmios en el intervalo 0-12 V.
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

voltaje_v = np.linspace(0, 12, 121)
figura, eje = plt.subplots(figsize=(8, 4.5), layout="constrained")
eje.plot(voltaje_v, voltaje_v ** 2 / 12, label="12 Ω", color="#176B87")
eje.plot(voltaje_v, voltaje_v ** 2 / 24, label="24 Ω",
         color="#B45309", linestyle="--")
eje.set_xlabel("Voltaje [V]")
eje.set_ylabel("Potencia [W]")
eje.set_title("Potencia disipada según el modelo óhmico")
eje.set_xlim(0, 12)
eje.grid(True, alpha=0.25)
eje.legend(title="Escenario")

carpeta = Path(__file__).resolve().parent / "resultados"
carpeta.mkdir(exist_ok=True)
figura.savefig(carpeta / "10_potencia.png", dpi=180, bbox_inches="tight")
figura.savefig(carpeta / "10_potencia.svg", bbox_inches="tight")
plt.show()
plt.close(figura)
print("Gráfica guardada en resultados/10_potencia.png y .svg.")
# Las unidades y los supuestos del modelo deben acompañar la figura en el informe.
