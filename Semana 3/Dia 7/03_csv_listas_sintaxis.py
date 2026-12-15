# Tema: crear CSV desde listas con csv.writer; alternativa a DictWriter.
# Ejemplo genérico en memoria. No se crea un segundo CSV en disco.
import csv
from io import StringIO

encabezado = ["codigo", "nombre", "cantidad"]
primera_fila = ["A01", "Carpeta, azul", 3]
otras_filas = [["A02", "Cuaderno", 5], ["A03", "Lápiz", 2]]

with StringIO(newline="") as archivo:
    escritor = csv.writer(archivo, delimiter=",")
    # writer no interpreta nombres de campos: el encabezado es otra lista.
    escritor.writerow(encabezado)
    escritor.writerow(primera_fila)
    escritor.writerows(otras_filas)
    print(archivo.getvalue())

# La posición manda: fila[0] es codigo, fila[1] nombre y fila[2] cantidad.
# writer no comprueba que cada lista tenga tantas celdas como el encabezado.
# Una lista desordenada puede producir un CSV legible pero con datos erróneos.
# No construyas las líneas con join: csv se encarga de comas y comillas.
# delimiter cambia el separador; escritor y lector deben usar el mismo.
# Prueba: cambia la cantidad de A02 conservando el orden de sus columnas.
