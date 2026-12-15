# Problema: corregir la turbidez de M02, capturada como 18.5 NTU, a 16.2 NTU.
# Requisito: ejecutar 08. Se conservan las otras siete muestras y sus datos.
# La corrección proviene de la revisión de la captura, no de un cálculo.
import csv
from pathlib import Path

ruta = Path(__file__).with_name("registro_ingenieria.csv")
campos = ["id_muestra", "etapa", "ph", "turbidez_ntu", "oxigeno_mg_l", "temperatura_c"]
id_buscado = "M02"

if not ruta.is_file():
    raise SystemExit("Falta registro_ingenieria.csv. Ejecuta 02, 08 y después 10.")

with ruta.open("r", encoding="utf-8", newline="") as archivo:
    lector = csv.DictReader(archivo, strict=True)
    if lector.fieldnames != campos:
        raise SystemExit("Encabezado incorrecto. No se modificó el CSV.")
    muestras = list(lector)

# Revisamos todas las filas antes de abrir el archivo para reemplazarlo.
# Un campo vacío como la turbidez de M06 se conserva para la validación posterior.
ids = []
for muestra in muestras:
    if None in muestra or None in muestra.values():
        raise SystemExit("Hay columnas de más o de menos. No se modificó el CSV.")
    identificador = muestra["id_muestra"]
    if not identificador.strip() or identificador in ids:
        raise SystemExit("Identificadores vacíos o repetidos. No se modificó el CSV.")
    ids.append(identificador)

encontrada = False
for muestra in muestras:
    if muestra["id_muestra"] == id_buscado:
        anterior = muestra["turbidez_ntu"]
        muestra["turbidez_ntu"] = "16.2"
        encontrada = True
        break

if not encontrada:
    raise SystemExit(f"Muestra {id_buscado} sin coincidencias. No se modificó el CSV.")

with ruta.open("w", encoding="utf-8", newline="") as archivo:
    escritor = csv.DictWriter(archivo, fieldnames=campos)
    escritor.writeheader()
    escritor.writerows(muestras)

# Volvemos a leer: comprobar la lista en memoria no demuestra que se guardó.
with ruta.open("r", encoding="utf-8", newline="") as archivo:
    for muestra in csv.DictReader(archivo):
        if muestra["id_muestra"] == id_buscado:
            print(f"M02: {anterior} -> {muestra['turbidez_ntu']} NTU guardados.")

print(f"Se conservaron {len(muestras)} muestras.")
# Repetir la corrección deja otra vez 16.2 NTU, sin agregar registros.
