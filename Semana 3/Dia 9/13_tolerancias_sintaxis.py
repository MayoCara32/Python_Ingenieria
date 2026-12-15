# Tema: comparar resultados decimales y arreglos con una tolerancia explícita.
import math
import numpy as np

resultado = 0.1 + 0.2
print("Suma representada:", repr(resultado))
print("Igualdad exacta con 0.3:", resultado == 0.3)
assert math.isclose(resultado, 0.3, rel_tol=1e-12, abs_tol=1e-12)

esperado = np.array([0.0, 0.3, 0.6])
obtenido = np.array([1e-13, 0.1 + 0.2, 0.2 + 0.4])
# Comprobamos la forma antes: allclose permite broadcasting, que podría ocultar
# que se compararon una fila y una columna en lugar de dos series iguales.
assert obtenido.shape == esperado.shape, "Las formas deben coincidir."
assert np.allclose(obtenido, esperado, rtol=1e-12, atol=1e-12), "Diferencia fuera de tolerancia."
print("Comparaciones con tolerancia correctas.")

# allclose usa |obtenido-esperado| <= atol + rtol*|esperado|.
# atol tiene las unidades del dato; rtol es relativo. Cerca de cero importa atol.
# La tolerancia se elige para el cálculo; no se aumenta para ocultar un fallo.
# NaN no se considera igual de forma predeterminada.
# Evita assert obtenido == esperado: esa expresión genera varias condiciones.
