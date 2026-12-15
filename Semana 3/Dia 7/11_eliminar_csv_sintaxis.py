# Tema: eliminar por criterio, conservar las demás filas y reescribir el CSV.
import csv
from io import StringIO

archivo = StringIO("codigo,cantidad\nA01,3\nA02,5\nA03,2\n", newline="")
lector = csv.DictReader(archivo)
campos = lector.fieldnames
registros = list(lector)
codigo_eliminar = "A02"
restantes = []

# Construir otra lista evita saltarse elementos al modificar la lista recorrida.
# Se conservan el orden y todas las columnas de las filas que no coinciden.
for registro in registros:
    if registro["codigo"] != codigo_eliminar:
        restantes.append(registro)

eliminados = len(registros) - len(restantes)
if eliminados > 0:
    archivo.seek(0)
    archivo.truncate(0)
    escritor = csv.DictWriter(archivo, fieldnames=campos)
    escritor.writeheader()
    escritor.writerows(restantes)

print("Filas eliminadas:", eliminados)
print(archivo.getvalue())
archivo.close()

# En disco se reemplaza la tabla con modo "w" DESPUÉS de leerla y filtrarla.
# Eliminar una fila no es vaciar una celda ni borrar el archivo completo.
# Si el criterio coincidiera con varias filas, este filtro eliminaría todas.
# En las aplicaciones se exige que los identificadores sean únicos.
# Prueba: cambia codigo_eliminar a A99; se eliminan cero filas.
