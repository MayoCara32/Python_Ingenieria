# Tema: leer CSV y acceder a una celda por posición o por nombre.
import csv
from io import StringIO

texto = 'codigo,nombre,cantidad\nA01,"Carpeta, azul",3\nA02,Cuaderno,\n'
archivo = StringIO(texto, newline="")
lector = csv.reader(archivo)

# next avanza una fila. [] es el valor alternativo si el archivo está vacío.
encabezado = next(lector, [])
print("Encabezado:", encabezado)
for fila in lector:
    print("Por posición:", fila[0], fila[1], fila[2])
    print("Tipo leído:", type(fila[0]).__name__)  # '3' es str, no int.

# El recorrido anterior consumió el archivo. seek(0) vuelve al inicio.
# Al trabajar en disco también podemos cerrar y volver a abrir en modo "r".
archivo.seek(0)
lector = csv.DictReader(archivo)
print("Nombres de campos:", lector.fieldnames)
for registro in lector:
    print("Por nombre:", registro["codigo"], registro["cantidad"])

# DictReader toma la primera fila como encabezado; no la devuelve como dato.
# Una celda vacía se lee como "". Una columna ausente puede aparecer como None.
# Las columnas adicionales se agrupan bajo la clave None: se validan después.
# reader y DictReader son recorridos: para reutilizar sus datos, usa list(lector)
# ANTES de consumirlos. Esto carga todos los registros en memoria.
archivo.close()
# Prueba: busca A02 por su código, sin depender de su número de fila.
