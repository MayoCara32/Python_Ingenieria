# Tema: try, except, else y finally; continuar tras un error recuperable.
import csv
import math
from io import StringIO

textos = ["8.5", "ERROR", "", "nan", "inf", "6.0"]
suma = 0.0
cantidad = 0

for texto in textos:
    try:
        # Limita try a la operación que puede fallar; no ocultes otros errores.
        numero = float(texto)
    except ValueError:
        print(f"{texto!r}: no se puede convertir; continuamos con el siguiente.")
        continue
    else:
        # else solo se ejecuta si try no lanzó una excepción.
        if not math.isfinite(numero):
            print(f"{texto!r}: convertido, pero no finito.")
            continue
        suma += numero
        cantidad += 1

if cantidad > 0:
    print(f"Promedio de valores aceptados: {suma / cantidad:.2f}")
else:
    print("Sin valores aceptados; no se divide entre cero.")

# Un fallo del formato CSV es distinto de un fallo al convertir una celda.
# strict=True detecta, por ejemplo, una comilla que no se cierra.
archivo = StringIO('codigo,valor\nA01,"sin cierre\n', newline="")
try:
    registros = list(csv.DictReader(archivo, strict=True))
except csv.Error as error:
    print("Formato CSV incorrecto:", error)
finally:
    # finally ocurre haya o no error: aquí se libera el recurso.
    # En los archivos de disco normalmente preferimos with, que hace el cierre.
    archivo.close()

print("Archivo en memoria cerrado:", archivo.closed)
# FileNotFoundError: ruta inexistente. PermissionError: acceso denegado.
# Ambas pertenecen a OSError; se capturan antes si necesitan mensajes distintos.
# Evita "except:" o ignorar el error: el usuario necesita saber qué falló.
