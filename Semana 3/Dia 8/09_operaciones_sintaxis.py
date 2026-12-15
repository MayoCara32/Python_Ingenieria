# Tema: operaciones elemento a elemento y uso de un escalar.
import numpy as np

a = np.array([2, 4, 6], dtype=float)
b = np.array([1, 2, 3], dtype=float)

print("Suma:", a + b)
print("Resta:", a - b)
print("Producto por posición:", a * b)
print("Cociente por posición:", a / b)
print("Cuadrados:", a ** 2)
print("Cada dato más 10:", a + 10)
print("Cada dato por 0.5:", a * 0.5)

# Una lista * 2 repite sus elementos; un ndarray * 2 multiplica sus valores.
print("Lista por 2:", [2, 4, 6] * 2)
print("Arreglo por 2:", a * 2)

# Aplicar un escalar a todo el arreglo es el caso más simple de broadcasting.
# Aquí a y b tienen la misma forma y cada posición representa una pareja.
# * no es multiplicación matricial. No necesitamos álgebra matricial este día.
# Formas (3,) y (3, 1) pueden producir una tabla (3, 3), no tres resultados.
# Revisa shape antes de combinar series y evita denominadores cero.
# Prueba: calcula (a + b) / 2 y contrasta cada posición a mano.
