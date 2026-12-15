# Tema: agregar filas sin repetir el encabezado ni reemplazar las anteriores.
import csv
from io import StringIO

texto = "codigo,cantidad\nA01,3\n"
archivo = StringIO(texto, newline="")
lector = csv.DictReader(archivo)
codigos_guardados = []
for registro in lector:
    codigos_guardados.append(registro["codigo"])

nuevos = [["A01", 3], ["A02", 5], ["A02", 5], ["A03", 2]]
pendientes = []
for fila in nuevos:
    # Comprobamos tanto el contenido anterior como el lote que vamos formando.
    if fila[0] not in codigos_guardados:
        pendientes.append(fila)
        codigos_guardados.append(fila[0])

# En memoria situamos el cursor al final; 2 significa el final del contenido.
# En disco open(..., "a", encoding="utf-8", newline="") agrega al final.
# El modo "a" no comprueba duplicados: esa decisión corresponde al programa.
archivo.seek(0, 2)
escritor = csv.writer(archivo)
escritor.writerows(pendientes)  # No escribir de nuevo el encabezado.
print(archivo.getvalue())
print("Filas agregadas:", len(pendientes))
archivo.close()

# "a" también crea un archivo inexistente, pero sin encabezado si no lo escribes.
# En una práctica que ya inició conviene exigir que exista la tabla esperada.
# Prueba: incluye otra fila A03; solo debe quedar un registro con ese código.
