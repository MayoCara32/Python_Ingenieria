# Problema: calcular la reducción de turbidez entre la entrada y la salida.
# Requisito: ejecutar 12. Para introducir la conversión usamos M01 y M04,
# cuyas capturas son numéricas; la revisión general de M05-M07 viene en 16.
# Supuesto: las dos muestras representan condiciones comparables del proceso.
import csv
from pathlib import Path

ruta = Path(__file__).with_name("registro_ingenieria.csv")
campos = ["id_muestra", "etapa", "ph", "turbidez_ntu", "oxigeno_mg_l", "temperatura_c"]

if not ruta.is_file():
    raise SystemExit("Falta registro_ingenieria.csv. Ejecuta la secuencia desde 02.")

turbidez_entrada = None
turbidez_salida = None
with ruta.open("r", encoding="utf-8", newline="") as archivo:
    lector = csv.DictReader(archivo, strict=True)
    if lector.fieldnames != campos:
        raise SystemExit("El encabezado no coincide con el de la práctica.")
    for muestra in lector:
        if None in muestra or None in muestra.values():
            raise SystemExit("Hay columnas de más o de menos.")
        if muestra["id_muestra"] == "M01":
            turbidez_entrada = float(muestra["turbidez_ntu"].strip())
        elif muestra["id_muestra"] == "M04":
            turbidez_salida = float(muestra["turbidez_ntu"].strip())

if turbidez_entrada is None or turbidez_salida is None:
    raise SystemExit("Se necesitan M01 y M04 para comparar entrada y salida.")
if turbidez_entrada <= 0:
    raise SystemExit("La turbidez de entrada debe ser positiva para calcular el porcentaje.")

# Se conserva la precisión durante el cálculo y se formatea solo al imprimir.
reduccion_ntu = turbidez_entrada - turbidez_salida
reduccion_porcentaje = reduccion_ntu / turbidez_entrada * 100
print(f"Turbidez de entrada: {turbidez_entrada:.2f} NTU")
print(f"Turbidez de salida: {turbidez_salida:.2f} NTU")
print(f"Reducción: {reduccion_ntu:.2f} NTU ({reduccion_porcentaje:.2f} %)")
# Resultado: 42.20 NTU y 93.78 %. El cálculo no modifica el CSV.
# Un dato no numérico en M01/M04 detendría esta versión básica; ver 17 y 18.
