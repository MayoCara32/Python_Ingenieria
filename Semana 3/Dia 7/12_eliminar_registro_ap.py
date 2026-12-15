# Problema: retirar M08 porque el ejercicio confirma que duplica la captura M04.
# Requisito: ejecutar 10. Se conserva M04 como captura original.
# Dos mediciones iguales no prueban por sí solas que exista un duplicado.
import csv
from pathlib import Path

ruta = Path(__file__).with_name("registro_ingenieria.csv")
campos = ["id_muestra", "etapa", "ph", "turbidez_ntu", "oxigeno_mg_l", "temperatura_c"]
id_eliminar = "M08"

if not ruta.is_file():
    raise SystemExit("Falta registro_ingenieria.csv. Ejecuta la secuencia desde 02.")

with ruta.open("r", encoding="utf-8", newline="") as archivo:
    lector = csv.DictReader(archivo, strict=True)
    if lector.fieldnames != campos:
        raise SystemExit("Encabezado incorrecto. No se modificó el CSV.")
    muestras = list(lector)

ids = []
for muestra in muestras:
    if None in muestra or None in muestra.values():
        raise SystemExit("Hay columnas de más o de menos. No se modificó el CSV.")
    identificador = muestra["id_muestra"]
    if not identificador.strip() or identificador in ids:
        raise SystemExit("Identificadores vacíos o repetidos. No se modificó el CSV.")
    ids.append(identificador)

restantes = []
for muestra in muestras:
    if muestra["id_muestra"] != id_eliminar:
        restantes.append(muestra)

eliminadas = len(muestras) - len(restantes)
if eliminadas > 0:
    with ruta.open("w", encoding="utf-8", newline="") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(restantes)
else:
    print("M08 ya no está en el archivo; no se necesita reescribir.")

# Confirmamos el resultado leyendo el archivo de nuevo.
with ruta.open("r", encoding="utf-8", newline="") as archivo:
    guardadas = list(csv.DictReader(archivo))
print(f"Muestras eliminadas: {eliminadas}. Quedan {len(guardadas)} registros.")
print("Identificadores conservados:", [muestra["id_muestra"] for muestra in guardadas])
# Resultado del flujo: M01-M07; M02 conserva su corrección y M04 sigue presente.
