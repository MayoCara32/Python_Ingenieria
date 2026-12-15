# Tema: aplicar funciones de NumPy a todos los elementos de un arreglo.
import numpy as np

valores = np.array([-3.0, -1.5, 0.0, 2.5])
cuadrados = np.array([0, 1, 4, 9], dtype=float)
angulos_rad = np.array([0, np.pi / 2, np.pi], dtype=float)

print("Valores absolutos:", np.abs(valores))
print("Raíces:", np.sqrt(cuadrados))
print("Senos:", np.sin(angulos_rad))

# Muchas funciones numéricas de NumPy trabajan por elemento (ufuncs).
# Las funciones trigonométricas reciben radianes, no grados.
# sqrt de un negativo real produce NaN y una advertencia: revisa el dominio.
# sin(pi) puede ser un número muy cercano a cero por la precisión de máquina.
decimales = np.array([1.23456, 2.34567])
redondeados = np.round(decimales, 2)
print("Original:", decimales)
print("Redondeado:", redondeados)
# np.round crea valores redondeados: no es lo mismo que formatear un print.
# No supongas un redondeo comercial de mitades; NumPy usa redondeo al par
# y la representación binaria también puede influir.
# Prueba: calcula np.sqrt(valores ** 2) y compáralo con np.abs(valores).
