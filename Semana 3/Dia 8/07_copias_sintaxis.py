# Tema: distinguir una referencia, una vista y una copia independiente.
import numpy as np

original = np.array([10, 20, 30, 40], dtype=float)
alias = original
vista = original[1:3]
copia = original[1:3].copy()

# La asignación no duplica los datos. Un corte básico también comparte datos.
alias[0] = 11
vista[0] = 99
print("Original tras modificar alias y vista:", original)
print("Copia tomada antes del cambio:", copia)

# copy() reserva datos independientes: este cambio no vuelve al arreglo original.
copia[0] = -5
print("Copia modificada:", copia)
print("Original conservado:", original)
print("La vista comparte memoria:", np.shares_memory(original, vista))
print("La copia comparte memoria:", np.shares_memory(original, copia))

# Convertir una selección en copia es útil antes de corregirla o normalizarla.
# La selección por máscara booleana, que veremos en 13, produce una copia.
# Prueba: cambia vista[1] y observa qué posición de original se modifica.
