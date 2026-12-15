# Problema: clasificar las siete muestras después de corregir M02 y retirar M08.
# Requisito: ejecutar 12. La revisión conserva las capturas originales del CSV.
# Reglas didácticas: pH entre 0 y 14, turbidez y oxígeno no negativos,
# y todas las magnitudes finitas. No son criterios normativos de calidad de agua.
# Temperatura: solo se exige finitud; aquí no se define un intervalo operativo.
import csv
import math
from pathlib import Path

RUTA = Path(__file__).with_name("registro_ingenieria.csv")
CAMPOS = ["id_muestra", "etapa", "ph", "turbidez_ntu", "oxigeno_mg_l", "temperatura_c"]


def validar_muestra(muestra):
    """Devuelve (diagnóstico, turbidez numérica); None indica una fila a revisar."""
    # DictReader usa la clave None cuando sobran columnas en una fila.
    if None in muestra:
        return "campos adicionales", None

    for campo in CAMPOS:
        dato = muestra.get(campo)
        if dato is None or dato.strip() == "":
            return f"incompleta ({campo})", None

    # Convertir y validar son pasos distintos. Un texto inválido no detiene
    # la revisión de las otras muestras; el manejo de excepciones se amplía en 17.
    valores = {}
    for campo in CAMPOS[2:]:
        try:
            valores[campo] = float(muestra[campo])
        except ValueError:
            return f"dato no numérico ({campo})", None

    # float("nan") y float("inf") no lanzan ValueError: se excluyen explícitamente.
    for campo in valores:
        if not math.isfinite(valores[campo]):
            return f"valor no finito ({campo})", None

    if not 0 <= valores["ph"] <= 14:
        return "fuera del intervalo del ejercicio (pH)", None
    if valores["turbidez_ntu"] < 0 or valores["oxigeno_mg_l"] < 0:
        return "valor negativo de turbidez u oxígeno disuelto", None

    return "válida", valores["turbidez_ntu"]


def revisar_archivo():
    if not RUTA.is_file():
        raise SystemExit("Falta registro_ingenieria.csv. Ejecuta la secuencia desde 02.")

    with RUTA.open("r", encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo, strict=True)
        if lector.fieldnames != CAMPOS:
            raise SystemExit("El encabezado no coincide con el de la práctica.")
        muestras = list(lector)

    validas = 0
    por_revisar = 0
    ids_vistos = []
    for numero, muestra in enumerate(muestras, start=1):
        estado, turbidez = validar_muestra(muestra)
        identificador = muestra.get("id_muestra") or f"Registro {numero}"

        # El primer identificador se conserva; sus repeticiones se marcan.
        if identificador in ids_vistos:
            estado, turbidez = "identificador repetido", None
        ids_vistos.append(identificador)
        print(f"{identificador}: {estado}")

        # Una turbidez 0.0 también es válida: usamos "is None", no "if turbidez".
        if turbidez is None:
            por_revisar += 1
        else:
            validas += 1

    print(f"Muestras válidas: {validas}. Muestras por revisar: {por_revisar}.")
    return validas, por_revisar


# Esta condición ejecuta la práctica al ejecutar el script, pero permite importar
# validar_muestra para probarla sin lanzar automáticamente toda la lectura.
if __name__ == "__main__":
    revisar_archivo()

# Resultado: M01-M04 válidas; M05 no numérica, M06 incompleta, M07 fuera de rango.
# En 18 se añaden mensajes controlados para fallos del archivo completo.
