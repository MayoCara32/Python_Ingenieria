# Problema: planear cinco escalones de carga entre 0 y 8000 N.
# El programa genera una consigna teórica; no controla una máquina real.
# Supuesto: cada escalón comienza 10 s después del anterior.
import numpy as np

cantidad = 5
fuerza_objetivo_n = np.linspace(0, 8000, cantidad)
tiempo_s = np.arange(cantidad) * 10.0
alargamiento_inicial_mm = np.zeros(cantidad)

print("Inicio de cada escalón en s:", tiempo_s)
print("Fuerzas objetivo en N:", fuerza_objetivo_n)
print("Arreglo inicial de trabajo en mm:", alargamiento_inicial_mm)

# Los ceros anteriores son una inicialización, no mediciones ya realizadas.
# Cinco puntos forman cuatro intervalos: 8000 / 4 = 2000 N entre consignas.
print(f"Incremento entre escalones: {fuerza_objetivo_n[1] - fuerza_objetivo_n[0]:.0f} N")
# Resultado: tiempos 0, 10, 20, 30, 40 s y fuerzas 0, 2000, 4000, 6000, 8000 N.
