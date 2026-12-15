# Problema: conservar observaciones utilizables de un ensayo de tracción.
# Hay ocho parejas; se excluyen fuerzas negativas y magnitudes no finitas.
# Son reglas de este ensayo de tracción, no de todos los problemas mecánicos.
import numpy as np

id_observacion = np.arange(1, 9)
fuerza_n = np.array([0, 2000, 4000, 6000, 8000, np.nan, -500, 7000], dtype=float)
alargamiento_mm = np.array([0, 0.025, 0.050, 0.075, 0.100, 0.120, 0.005, np.inf])

# Una misma máscara conserva la correspondencia entre fuerza y alargamiento.
validas = (
    np.isfinite(fuerza_n)
    & np.isfinite(alargamiento_mm)
    & (fuerza_n >= 0)
    & (alargamiento_mm >= 0)
)
ids_validos = id_observacion[validas]
fuerzas_validas_n = fuerza_n[validas]
alargamientos_validos_mm = alargamiento_mm[validas]

print("Observaciones válidas:", ids_validos)
print("Observaciones por revisar:", id_observacion[~validas])
print("Fuerzas válidas en N:", fuerzas_validas_n)
print("Alargamientos válidos en mm:", alargamientos_validos_mm)
print("Cantidad válida:", np.count_nonzero(validas))

# Resultado: 1-5 válidas y 6-8 por revisar. La carga cero es válida.
# No filtramos cada columna por separado: desalinearía las parejas.
# No sustituimos un NaN por cero porque inventaría una medición.
# Los arreglos originales conservan las observaciones excluidas del cálculo.
