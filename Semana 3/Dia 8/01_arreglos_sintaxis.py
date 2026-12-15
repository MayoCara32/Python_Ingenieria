# Tema: crear arreglos numéricos y reconocer su tipo, tamaño y forma.
# NumPy es una biblioteca externa. np es el alias que usaremos en esta clase.
import numpy as np

lista = [1, 2, 3, 4]
enteros = np.array(lista)
decimales = np.array(lista, dtype=float)

# Un ndarray almacena elementos de un mismo tipo; dtype=float admite decimales.
# Una lista puede mezclar tipos, pero eso no conviene para calcular magnitudes.
print("Lista:", lista)
print("Arreglo entero:", enteros)
print("Arreglo decimal:", decimales)
print("Tipo de objeto:", type(decimales).__name__)
print("Tipo de elementos:", decimales.dtype)
print("Dimensiones:", decimales.ndim)
print("Forma:", decimales.shape)  # (4,) significa un eje con cuatro elementos.
print("Elementos:", decimales.size)

# Dos listas de igual longitud forman una tabla de dos filas por tres columnas.
tabla = np.array([[1, 2, 3], [4, 5, 6]], dtype=float)
print("Tabla:\n", tabla)
print("Forma de la tabla:", tabla.shape)
print("Filas con len:", len(tabla))
print("Elementos con size:", tabla.size)

# No confundas len(tabla), que cuenta el primer eje, con el total de elementos.
# Para conservar decimales elige float ANTES de asignarlos: un arreglo entero
# no se convierte automáticamente al asignarle 2.5; podría perder la fracción.
# Prueba: cambia un dato y compara dtype, shape y size.
