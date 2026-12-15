# Problema: consultar el tramo central de un ensayo almacenado como tabla.
# Cada fila es una observación; columnas: fuerza [N], alargamiento [mm].
# No se mezclan columnas de unidades distintas al hacer un resumen.
import numpy as np

observaciones = np.array([
    [0, 0.000],
    [2000, 0.025],
    [4000, 0.050],
    [6000, 0.075],
    [8000, 0.100],
], dtype=float)

fuerza_n = observaciones[:, 0]
alargamiento_mm = observaciones[:, 1]
tramo_central = observaciones[1:4, :]

print("Fuerza por observación en N:", fuerza_n)
print("Alargamiento por observación en mm:", alargamiento_mm)
print("Tramo central [N, mm]:\n", tramo_central)
print(f"Último alargamiento: {observaciones[-1, 1]:.3f} mm")

# Se conservan juntas las filas: 2000/0.025, 4000/0.050 y 6000/0.075.
# Estas selecciones son vistas de la tabla: aquí solo se consultan.
# Antes de corregir una selección conviene estudiar las copias del par 07-08.
