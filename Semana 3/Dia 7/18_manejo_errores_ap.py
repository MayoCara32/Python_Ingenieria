# Problema: revisar un archivo de mediciones sin abandonar por una celda inválida.
# Requisito: ejecutar 12. Las reglas de datos son las mismas del programa 16.
# Los errores de una fila permiten continuar; un archivo ilegible detiene
# el reporte y devuelve un código de salida distinto de cero.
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
    with RUTA.open("r", encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo, strict=True)
        if lector.fieldnames != CAMPOS:
            raise ValueError("El encabezado no coincide con el de la práctica.")
        # Leemos antes de informar totales para no presentar un resumen parcial
        # si el lector encuentra un CSV mal formado a mitad del archivo.
        muestras = list(lector)

    validas = 0
    por_revisar = 0
    ids_vistos = []
    for numero, muestra in enumerate(muestras, start=1):
        estado, turbidez = validar_muestra(muestra)
        identificador = muestra.get("id_muestra") or f"Registro {numero}"
        if identificador in ids_vistos:
            estado, turbidez = "identificador repetido", None
        ids_vistos.append(identificador)

        if turbidez is None:
            por_revisar += 1
            print(f"REVISAR {identificador}: {estado}")
            continue
        validas += 1
        print(f"ACEPTADA {identificador}: {turbidez:.2f} NTU")

    print(f"Muestras válidas: {validas}. Muestras por revisar: {por_revisar}.")
    if not muestras:
        print("Archivo con encabezado, pero sin mediciones.")
    # No reemplazamos errores con cero: eso alteraría los cálculos posteriores.
    return validas, por_revisar


def main():
    try:
        revisar_archivo()
    except FileNotFoundError:
        raise SystemExit("Falta registro_ingenieria.csv. Ejecuta 02 o 04.")
    except PermissionError:
        raise SystemExit("No se puede leer el CSV: revisa permisos o bloqueo del archivo.")
    except UnicodeError:
        raise SystemExit("El archivo no es texto UTF-8 válido.")
    except csv.Error as error:
        raise SystemExit(f"Formato CSV incorrecto: {error}")
    except ValueError as error:
        raise SystemExit(str(error))
    except OSError as error:
        raise SystemExit(f"No se pudo acceder al archivo: {error}")


if __name__ == "__main__":
    main()

# Resultado normal: 4 aceptadas y 3 por revisar; M05 no impide revisar M06 y M07.
# Las pruebas de archivos dañados se realizan en una carpeta temporal.
# No se altera el registro de la clase para demostrar errores.
