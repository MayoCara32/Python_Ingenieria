# Problema: identificar de dónde salen los parámetros antes de usar el modelo.
# Archivo didáctico sintético. Cada fila representa un escenario independiente.
import csv
from pathlib import Path

ruta = Path(__file__).with_name("lotes_ejemplo.csv")
with ruta.open(encoding="utf-8", newline="") as archivo:
    lector = csv.DictReader(archivo)
    print("Fuente:", ruta.name)
    print("Encabezado:", lector.fieldnames)
    for fila in lector:
        print(f"{fila['lote']}: {fila['piezas']} piezas, "
              f"{fila['preparacion_min']} min de preparación, "
              f"{fila['ciclo_s']} s/pieza, {fila['disponible_min']} min disponibles.")

# La preparación pertenece al lote entero. Solo el ciclo se multiplica por piezas.
# Anota las unidades al incorporar datos de otra fuente.
