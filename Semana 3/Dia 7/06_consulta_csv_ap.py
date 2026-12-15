# Problema: localizar la muestra del filtro y consultar las etapas registradas.
# Requisito: ejecutar 02 o 04. Esta consulta no modifica el CSV.
import csv
from pathlib import Path

ruta = Path(__file__).with_name("registro_ingenieria.csv")
campos = ["id_muestra", "etapa", "ph", "turbidez_ntu", "oxigeno_mg_l", "temperatura_c"]
id_buscado = "M03"

if not ruta.is_file():
    raise SystemExit("Falta registro_ingenieria.csv. Ejecuta 02 o 04.")

with ruta.open("r", encoding="utf-8", newline="") as archivo:
    lector = csv.DictReader(archivo, strict=True)
    if lector.fieldnames != campos:
        raise SystemExit("El encabezado no coincide con el de la práctica.")
    muestras = list(lector)

# Primero descartamos una tabla con columnas de más o de menos.
for muestra in muestras:
    if None in muestra or None in muestra.values():
        raise SystemExit("Una fila tiene una cantidad incorrecta de columnas.")

encontrada = False
for muestra in muestras:
    print(f"{muestra['id_muestra']}: {muestra['etapa']}")
    if muestra["id_muestra"] == id_buscado:
        encontrada = True
        print(f"  Turbidez del filtro: {muestra['turbidez_ntu']} NTU")
        print(f"  Oxígeno disuelto: {muestra['oxigeno_mg_l']} mg/L")

if not encontrada:
    print(f"Muestra {id_buscado} sin coincidencias.")

print(f"Registros consultados: {len(muestras)}.")
# Resultado inicial: M03 tiene turbidez de 5.2 NTU y oxígeno de 6.1 mg/L.
# Cambia id_buscado a M99 para observar la búsqueda sin coincidencias.
