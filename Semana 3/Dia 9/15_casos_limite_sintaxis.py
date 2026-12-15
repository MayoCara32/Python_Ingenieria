# Tema: probar fronteras, ausencia de datos y entradas inválidas.
import math


def media_no_negativa(datos):
    if len(datos) == 0:
        raise ValueError("Se necesita al menos un dato.")
    for dato in datos:
        if not math.isfinite(dato) or dato < 0:
            raise ValueError("Los datos deben ser finitos y no negativos.")
    return sum(datos) / len(datos)


assert media_no_negativa([0]) == 0       # Frontera inferior válida.
assert media_no_negativa([4]) == 4       # Un solo elemento.
assert media_no_negativa([2, 4, 6]) == 4 # Caso habitual.

for datos in [[], [-1], [float("nan")], [float("inf")]]:
    try:
        media_no_negativa(datos)
    except ValueError:
        print("Rechazo esperado:", datos)
    else:
        # Fallar explícitamente evita confundir 'no ocurrió nada' con éxito.
        raise AssertionError(f"Debió rechazarse: {datos}")

# Un límite inclusivo necesita probar abajo, exactamente en el límite y arriba.
limite = 6.0
assert (5.9 <= limite) is True
assert (6.0 <= limite) is True
assert (6.1 <= limite) is False
print("Casos habituales, frontera y entradas inválidas comprobados.")
