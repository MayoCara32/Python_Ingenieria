# Problema: clasificar potencias según un umbral didáctico de 6 W.
# Se comprueba también el caso exactamente igual al umbral.
# Este umbral no establece la seguridad ni la potencia nominal de un componente.
import numpy as np


def cumple_umbral(potencia_w, limite_w):
    potencias = np.array(potencia_w, dtype=float)
    if potencias.ndim != 1 or potencias.size == 0:
        raise ValueError("Se necesita una serie no vacía de potencias.")
    if not np.all(np.isfinite(potencias)) or np.any(potencias < 0):
        raise ValueError("Las potencias deben ser finitas y no negativas.")
    if not np.isfinite(limite_w) or limite_w <= 0:
        raise ValueError("El umbral debe ser finito y positivo.")
    return potencias <= limite_w


potencia_w = np.array([0, 5.9, 6.0, 6.1])
esperado = np.array([True, True, True, False])
resultado = cumple_umbral(potencia_w, 6.0)
assert np.array_equal(resultado, esperado), "La frontera de 6 W debe incluirse."

for invalidas in [[], [-0.1], [np.nan], [np.inf]]:
    try:
        cumple_umbral(invalidas, 6.0)
    except ValueError:
        print("Captura inválida rechazada:", invalidas)
    else:
        raise AssertionError("Se aceptó una captura inválida.")

print("Potencias en W:", potencia_w)
print("Cumplen el umbral del ejercicio:", resultado)
# En 18 la selección se aplica a los dos escenarios, junto con sus gráficas.
