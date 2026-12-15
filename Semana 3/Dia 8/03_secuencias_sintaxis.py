# Tema: crear series regulares y arreglos inicializados sin escribir cada dato.
import numpy as np

# arange(inicio, fin, paso) excluye fin; es apropiado para pasos enteros.
indices = np.arange(0, 6, 2)
print("arange:", indices)  # 0, 2, 4; el 6 no se incluye.

# linspace(inicio, fin, cantidad) incluye ambos extremos de forma predeterminada.
# El tercer argumento cuenta puntos, no indica el tamaño del paso.
puntos = np.linspace(0, 1, 5)
print("linspace:", puntos)  # 0, 0.25, 0.50, 0.75, 1.
print("Sin extremo final:", np.linspace(0, 1, 4, endpoint=False))

ceros = np.zeros(4, dtype=float)
unos = np.ones(4, dtype=float)
print("Ceros:", ceros)
print("Unos:", unos)
print("Tabla de ceros:\n", np.zeros((2, 3)))

# Para divisiones decimales con un número conocido de puntos, usa linspace.
# arange con pasos decimales puede acumular diferencias de representación.
# Cero es un dato numérico, no un indicador automático de dato faltante.
# Prueba: usa 6 puntos entre 0 y 10. ¿Cuántos intervalos hay?
