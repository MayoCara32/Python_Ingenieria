# Tema: acceder a elementos, intervalos y columnas de un arreglo.
import numpy as np

datos = np.array([10, 20, 30, 40, 50, 60], dtype=float)
print("Primero:", datos[0])
print("Último:", datos[-1])
print("Del índice 1 al 3:", datos[1:4])  # El límite derecho no se incluye.
print("Primeros tres:", datos[:3])
print("Desde el cuarto:", datos[3:])
print("Cada dos:", datos[::2])

# En dos dimensiones se separan los índices con una coma: [fila, columna].
tabla = np.array([[1, 10], [2, 20], [3, 30]], dtype=float)
print("Elemento fila 1, columna 0:", tabla[1, 0])
print("Segunda fila:", tabla[1, :])
print("Segunda columna:", tabla[:, 1])
print("Dos primeras filas:\n", tabla[:2, :])

# Un índice que no existe lanza IndexError; un intervalo puede quedar vacío.
print("Intervalo vacío:", datos[20:25])
# Los índices empiezan en 0. Las columnas de una tabla deben tener significado
# conocido: NumPy no les asigna nombres como hace DictReader.
# Prueba: selecciona las dos últimas filas y únicamente su segunda columna.
