# Primera versión del proyecto: evaluar si cada lote cabe en su propio turno.
# Datos sintéticos de una estación con preparación única y ciclo constante.
import csv
from pathlib import Path

RUTA = Path(__file__).with_name("lotes_ejemplo.csv")
CAMPOS = ["lote", "piezas", "preparacion_min", "ciclo_s", "disponible_min"]


def leer_entero(texto, campo, minimo):
    try:
        valor = int(texto)
    except (TypeError, ValueError):
        raise ValueError(f"{campo}: se esperaba un entero, se recibió {texto!r}.") from None
    if valor < minimo:
        raise ValueError(f"{campo}: debe ser al menos {minimo}.")
    return valor


def evaluar_lote(piezas, preparacion_min, ciclo_s, disponible_min):
    """Calcula requerido, margen y decisión a partir de entradas ya validadas."""
    preparacion_s = 0
    if piezas > 0:
        preparacion_s = preparacion_min * 60
    requerido_s = preparacion_s + piezas * ciclo_s
    margen_s = disponible_min * 60 - requerido_s
    return requerido_s, margen_s, margen_s >= 0


def emitir_informe(ruta):
    with ruta.open(encoding="utf-8-sig", newline="") as archivo:
        lector = csv.DictReader(archivo, strict=True)
        if lector.fieldnames != CAMPOS:
            raise ValueError("Se esperaba este encabezado: " + ", ".join(CAMPOS))

        caben = 0
        exceden = 0
        por_revisar = 0
        for fila in lector:
            # Una celda inválida se informa con su línea de origen. Las demás
            # filas representan escenarios independientes y se pueden procesar.
            try:
                if None in fila or None in fila.values():
                    raise ValueError("Se requieren cinco columnas por fila.")
                lote = fila["lote"].strip()
                if not lote:
                    raise ValueError("Falta el identificador del lote.")
                piezas = leer_entero(fila["piezas"], "piezas", 0)
                preparacion = leer_entero(fila["preparacion_min"], "preparacion_min", 0)
                ciclo = leer_entero(fila["ciclo_s"], "ciclo_s", 1)
                disponible = leer_entero(fila["disponible_min"], "disponible_min", 0)
            except ValueError as error:
                print(f"Línea {lector.line_num} por revisar: {error}")
                por_revisar += 1
                continue

            requerido, margen, cabe = evaluar_lote(piezas, preparacion, ciclo, disponible)
            if cabe:
                decision = "cabe"
                caben += 1
            else:
                decision = "excede el turno"
                exceden += 1
            print(f"{lote} | requerido {requerido} s | margen {margen:+d} s | {decision}")

    print(f"Caben: {caben}. Exceden el turno: {exceden}. Por revisar: {por_revisar}.")


if __name__ == "__main__":
    try:
        emitir_informe(RUTA)
    except (OSError, ValueError, csv.Error) as error:
        raise SystemExit(f"No se pudo completar el informe de {RUTA.name}: {error}")
