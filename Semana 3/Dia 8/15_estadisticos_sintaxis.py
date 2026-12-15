# Tema: resumir datos con estadísticos básicos y elegir el eje de reducción.
import numpy as np

datos = np.array([2, 4, 4, 6], dtype=float)
print("Cantidad:", datos.size)
print("Suma:", np.sum(datos))
print("Mínimo:", np.min(datos))
print("Máximo:", np.max(datos))
print("Media:", np.mean(datos))
print("Mediana:", np.median(datos))
print("Amplitud:", np.ptp(datos))  # Máximo menos mínimo.
print("Desviación con N:", np.std(datos, ddof=0))
print("Desviación con N-1:", np.std(datos, ddof=1))

# std usa divisor N-ddof: ddof=0 describe este conjunto completo.
# ddof=1 corresponde a la desviación muestral y necesita al menos dos datos.
# No confundas desviación estándar con error de medición o incertidumbre.
# Antes de resumir, comprueba que haya datos y decide cómo tratar los no finitos.

# Ampliación: cada columna de esta tabla es una variable comparable entre filas.
tabla = np.array([[2, 10], [4, 20], [6, 30]], dtype=float)
print("Media de cada columna:", np.mean(tabla, axis=0))
print("Media de cada fila:", np.mean(tabla, axis=1))
# axis=0 reduce las filas; axis=1 reduce las columnas.
# Sin axis se combinan todos los valores: solo tiene sentido con unidades compatibles.
# Prueba: cambia datos a [4, 4, 4, 4]; la desviación debe ser cero.
