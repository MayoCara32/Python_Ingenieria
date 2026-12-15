# Problema: descontar un desfase conocido de 0.010 mm del sensor de elongación.
# Se conserva la serie cruda para comparar la corrección con la captura original.
# El desfase es un dato del ejercicio, no una calibración estimada por el código.
import numpy as np

lectura_cruda_mm = np.array([0.010, 0.035, 0.060, 0.085, 0.110], dtype=float)
desfase_mm = 0.010
alargamiento_corregido_mm = lectura_cruda_mm.copy()
alargamiento_corregido_mm -= desfase_mm

print("Lectura cruda en mm:", lectura_cruda_mm)
print("Alargamiento corregido en mm:", alargamiento_corregido_mm)
print("Comparten memoria:", np.shares_memory(lectura_cruda_mm, alargamiento_corregido_mm))

# Resultado aproximado: 0, 0.025, 0.050, 0.075, 0.100 mm.
# La representación binaria puede dejar diferencias diminutas en decimales.
# No se redondean los datos antes del cálculo posterior.
# Usar lectura_cruda_mm como simple alias habría alterado la evidencia original.
