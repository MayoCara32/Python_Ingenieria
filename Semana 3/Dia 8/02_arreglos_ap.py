# Problema: organizar cinco observaciones de un ensayo de tracción.
# Cada fuerza corresponde al alargamiento que ocupa la misma posición.
# Datos didácticos: probeta uniforme, carga axial y deformaciones pequeñas.
import numpy as np

fuerza_n = np.array([0, 2000, 4000, 6000, 8000], dtype=float)
alargamiento_mm = np.array([0, 0.025, 0.050, 0.075, 0.100], dtype=float)

# Comprobar la correspondencia evita combinar observaciones de distinto tamaño.
if fuerza_n.shape != alargamiento_mm.shape:
    raise SystemExit("Debe existir un alargamiento por cada lectura de fuerza.")

print("Fuerzas en N:", fuerza_n)
print("Alargamientos en mm:", alargamiento_mm)
print("Número de observaciones:", fuerza_n.size)
print("Forma de cada serie:", fuerza_n.shape)
print("Tipo numérico de los alargamientos:", alargamiento_mm.dtype)

# Los arreglos no guardan unidades: se indican en nombres, comentarios y salidas.
# Resultado esperado: dos series de 5 elementos; se conserva el valor 0.025 mm.
# Este archivo solo organiza las entradas; el esfuerzo se calculará en 10.
