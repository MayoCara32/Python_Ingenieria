# Tema: reconocer el origen, el esquema y el tipo de una tabla.
import csv
from io import StringIO

texto = "nombre,cantidad\nazul,3\nverde,5\n"
with StringIO(texto) as archivo:
    lector = csv.DictReader(archivo)
    print("Campos:", lector.fieldnames)
    for fila in lector:
        cantidad = int(fila["cantidad"])
        print(fila["nombre"], cantidad + 1)

# DictReader conserva el texto del CSV. Convertir "3" permite sumarle 1.
# Prueba: cambia una cantidad y predice qué línea de la salida cambiará.
