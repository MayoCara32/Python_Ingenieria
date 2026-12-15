# Tema: crear texto CSV desde diccionarios con csv.DictWriter.
# CSV representa una tabla: una fila por registro y una columna por campo.
# Este ejemplo de sintaxis usa datos genéricos; no modifica archivos del disco.
import csv
from io import StringIO

# StringIO es un archivo de texto en memoria. Permite observar el CSV generado.
# DictWriter también acepta un archivo de disco abierto para escritura.
archivo = StringIO(newline="")
campos = ["codigo", "nombre", "cantidad"]

# El orden de las claves puede ser distinto: fieldnames ordena las columnas.
registro = {"cantidad": 3, "nombre": "Carpeta, azul", "codigo": "A01"}
otros_registros = [
    {"codigo": "A02", "nombre": "Cuaderno", "cantidad": 5},
    {"codigo": "A03", "nombre": "Lápiz", "cantidad": 2},
]

escritor = csv.DictWriter(archivo, fieldnames=campos)
escritor.writeheader()           # Escribe los nombres de columna una sola vez.
escritor.writerow(registro)      # Recibe un diccionario: una fila.
escritor.writerows(otros_registros)  # Recibe varios diccionarios: varias filas.

# getvalue() permite ver todo el texto, sin tener que leer desde el cursor.
# Observa las comillas de "Carpeta, azul": csv protege la coma dentro del dato.
# Los números también se guardan como texto; el CSV no conserva tipos Python.
print(archivo.getvalue())
archivo.close()

# En disco se utiliza with ruta.open("w", encoding="utf-8", newline="").
# "w" crea el archivo o REEMPLAZA su contenido; with lo cierra al terminar.
# UTF-8 conserva acentos y newline="" deja a csv gestionar los saltos de línea.
# Prueba: cambia el orden de campos y observa cómo se reordena cada fila.
