# Integrador de sintaxis: preparar, seleccionar, transformar y resumir una serie.
# Los datos son genéricos; el problema de ingeniería está en el programa 18.
import numpy as np


def resumir(valores):
    """Devuelve indicadores o None si la selección está vacía."""
    if valores.size == 0:
        return None
    return {
        "cantidad": valores.size,
        "media": np.mean(valores),
        "minimo": np.min(valores),
        "maximo": np.max(valores),
        "desviacion": np.std(valores, ddof=0),
    }


originales = np.array([1, 2, np.nan, -1, 3, np.inf], dtype=float)
indices = np.arange(originales.size)
trabajo = originales.copy()

mascara = np.isfinite(trabajo) & (trabajo >= 0)
seleccion = trabajo[mascara]
transformados = seleccion * 2 + 1

print("Índices seleccionados:", indices[mascara])
print("Valores transformados:", transformados)
resumen = resumir(transformados)
if resumen is None:
    print("Sin datos válidos; no se calculan estadísticos.")
else:
    for nombre, valor in resumen.items():
        print(nombre, ":", valor)

print("Originales conservados:", originales)
# Resultado: índices 0, 1, 4; valores 3, 5, 7; media 5 y desviación 1.63299...
# Prueba: sustituye originales por una serie vacía y observa el mensaje.
