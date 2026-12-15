# Tema: actualizar una celda y distinguir memoria de contenido persistido.
import csv
from io import StringIO

archivo = StringIO("codigo,cantidad\nA01,3\nA02,5\n", newline="")
lector = csv.DictReader(archivo)
campos = lector.fieldnames
registros = list(lector)
codigo_buscado = "A02"
encontrado = False

for registro in registros:
    if registro["codigo"] == codigo_buscado:
        registro["cantidad"] = "8"  # Cambia el diccionario que está en memoria.
        encontrado = True
        break

print("Contenido antes de guardar:")
print(archivo.getvalue())  # A02 todavía tiene 5 en el archivo.

if encontrado:
    # Un CSV no tiene una instrucción UPDATE. Se reescribe la tabla completa.
    # En memoria, seek(0) vuelve al inicio y truncate(0) borra el texto anterior.
    # En disco, abrir en modo "w" cumple esa función de reemplazo.
    archivo.seek(0)
    archivo.truncate(0)
    escritor = csv.DictWriter(archivo, fieldnames=campos)
    escritor.writeheader()
    escritor.writerows(registros)
    print("Contenido después de guardar:")
    print(archivo.getvalue())
else:
    print("Código no encontrado; no se reescribe el contenido.")

archivo.close()
# No abras en "w" antes de terminar de leer: borrarías la fuente de datos.
# Una búsqueda por identificador no depende del orden físico de las filas.
# Prueba: busca A99 y comprueba que no se cambia ningún registro.
