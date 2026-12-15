# Problema: incorporar cuatro capturas recibidas después del lote inicial.
# Requisito: 02 o 04. M05-M07 contienen errores intencionales para revisión.
# M08 tiene otro identificador, pero se sabe que repite la captura de M04.
import csv
from pathlib import Path

ruta = Path(__file__).with_name("registro_ingenieria.csv")
campos = ["id_muestra", "etapa", "ph", "turbidez_ntu", "oxigeno_mg_l", "temperatura_c"]
nuevas_filas = [
    ["M05", "Salida", "ERROR", 2.5, 7.2, 22.1],
    ["M06", "Salida", 7.4, "", 7.5, 22.0],
    ["M07", "Salida", 15.2, 1.8, 7.6, 22.1],
    ["M08", "Salida", 7.3, 2.8, 7.0, 22.2],
]

if not ruta.is_file():
    raise SystemExit("Falta registro_ingenieria.csv. Ejecuta 02 o 04.")

ids_guardados = []
with ruta.open("r", encoding="utf-8", newline="") as archivo:
    lector = csv.DictReader(archivo, strict=True)
    if lector.fieldnames != campos:
        raise SystemExit("El encabezado no coincide. No se agregó ninguna fila.")
    for muestra in lector:
        if None in muestra or None in muestra.values():
            raise SystemExit("Hay columnas de más o de menos. No se agregó nada.")
        identificador = muestra["id_muestra"]
        if not identificador.strip() or identificador in ids_guardados:
            raise SystemExit("Hay identificadores vacíos o repetidos. Revisa el CSV.")
        ids_guardados.append(identificador)

pendientes = []
for fila in nuevas_filas:
    if fila[0] not in ids_guardados:
        pendientes.append(fila)
        ids_guardados.append(fila[0])

if pendientes:
    # La tabla ya tiene encabezado: únicamente anexamos las capturas pendientes.
    # Conservamos el salto de línea si el CSV fue editado a mano sin línea final.
    contenido = ruta.read_text(encoding="utf-8")
    with ruta.open("a", encoding="utf-8", newline="") as archivo:
        if contenido and not contenido.endswith(("\n", "\r")):
            archivo.write("\n")
        csv.writer(archivo).writerows(pendientes)

print(f"Muestras agregadas: {len(pendientes)}.")
print(f"Total de muestras: {len(ids_guardados)}.")
# Primera ejecución: 8 muestras. Repetir ahora: 0 agregadas, todavía 8.
# Si se ejecuta después de eliminar M08, volverá a incorporarla: respeta el orden.
