# Problema integrador: preparar, corregir y revisar el registro de una planta.
# Ejecución autónoma: REINICIA registro_ingenieria.csv y reproduce toda la práctica.
# Usa solo ese CSV; el programa puede ejecutarse desde cualquier carpeta.
# Reglas didácticas: pH 0-14, turbidez/oxígeno no negativos y magnitudes finitas.
# No son criterios normativos ni una certificación de calidad del agua.
import csv
import math
from pathlib import Path

RUTA = Path(__file__).with_name("registro_ingenieria.csv")
CAMPOS = ["id_muestra", "etapa", "ph", "turbidez_ntu", "oxigeno_mg_l", "temperatura_c"]
MUESTRAS_INICIALES = [
    {
        "id_muestra": "M01", "etapa": "Entrada", "ph": 7.2,
        "turbidez_ntu": 45.0, "oxigeno_mg_l": 2.1, "temperatura_c": 22.5,
    },
    {
        "id_muestra": "M02", "etapa": "Sedimentador", "ph": 7.0,
        "turbidez_ntu": 18.5, "oxigeno_mg_l": 4.8, "temperatura_c": 23.0,
    },
    {
        "id_muestra": "M03", "etapa": "Filtro", "ph": 7.1,
        "turbidez_ntu": 5.2, "oxigeno_mg_l": 6.1, "temperatura_c": 22.8,
    },
    {
        "id_muestra": "M04", "etapa": "Salida", "ph": 7.3,
        "turbidez_ntu": 2.8, "oxigeno_mg_l": 7.0, "temperatura_c": 22.2,
    },
]
FILAS_ADICIONALES = [
    ["M05", "Salida", "ERROR", 2.5, 7.2, 22.1],
    ["M06", "Salida", 7.4, "", 7.5, 22.0],
    ["M07", "Salida", 15.2, 1.8, 7.6, 22.1],
    ["M08", "Salida", 7.3, 2.8, 7.0, 22.2],
]


def guardar_muestras(muestras):
    """Reemplaza la tabla con encabezado y registros en el orden recibido."""
    with RUTA.open("w", encoding="utf-8", newline="") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=CAMPOS)
        escritor.writeheader()
        escritor.writerows(muestras)


def leer_muestras():
    """Carga la tabla y revisa su estructura antes de permitir cambios."""
    with RUTA.open("r", encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo, strict=True)
        if lector.fieldnames != CAMPOS:
            raise ValueError("El encabezado no coincide con el de la práctica.")
        muestras = list(lector)

    ids = []
    for muestra in muestras:
        if None in muestra or None in muestra.values():
            raise ValueError("Hay columnas de más o de menos.")
        identificador = muestra["id_muestra"]
        if not identificador.strip() or identificador in ids:
            raise ValueError("Identificadores vacíos o repetidos.")
        ids.append(identificador)
    return muestras


def crear_desde_listas():
    # La alternativa representa las mismas capturas con columnas posicionales.
    filas = []
    for muestra in MUESTRAS_INICIALES:
        fila = []
        for campo in CAMPOS:
            fila.append(muestra[campo])
        filas.append(fila)
    with RUTA.open("w", encoding="utf-8", newline="") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(CAMPOS)
        escritor.writerows(filas)


def agregar_muestras(filas):
    ids = []
    for muestra in leer_muestras():
        ids.append(muestra["id_muestra"])
    pendientes = []
    for fila in filas:
        if len(fila) != len(CAMPOS):
            raise ValueError("La captura nueva no tiene seis columnas.")
        if not str(fila[0]).strip():
            raise ValueError("La captura nueva no tiene identificador.")
        if fila[0] not in ids:
            pendientes.append(fila)
            ids.append(fila[0])
    if pendientes:
        contenido = RUTA.read_text(encoding="utf-8")
        with RUTA.open("a", encoding="utf-8", newline="") as archivo:
            if contenido and not contenido.endswith(("\n", "\r")):
                archivo.write("\n")
            csv.writer(archivo).writerows(pendientes)
    return len(pendientes)


def actualizar_turbidez(identificador, nueva_turbidez):
    muestras = leer_muestras()
    for muestra in muestras:
        if muestra["id_muestra"] == identificador:
            anterior = muestra["turbidez_ntu"]
            muestra["turbidez_ntu"] = str(nueva_turbidez)
            guardar_muestras(muestras)
            return anterior
    # Sin coincidencia no se abre el archivo en modo de reemplazo.
    raise ValueError(f"Muestra {identificador} sin coincidencias.")


def eliminar_muestra(identificador):
    muestras = leer_muestras()
    restantes = []
    for muestra in muestras:
        if muestra["id_muestra"] != identificador:
            restantes.append(muestra)
    eliminadas = len(muestras) - len(restantes)
    if eliminadas > 0:
        guardar_muestras(restantes)
    return eliminadas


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


def mostrar_resumen(muestras):
    turbideces_validas = []
    ids_vistos = []
    for numero, muestra in enumerate(muestras, start=1):
        estado, turbidez = validar_muestra(muestra)
        identificador = muestra.get("id_muestra") or f"Registro {numero}"
        if identificador in ids_vistos:
            estado, turbidez = "identificador repetido", None
        ids_vistos.append(identificador)
        print(f"{identificador}: {estado}")
        if turbidez is not None:
            turbideces_validas.append(turbidez)

    cantidad_valida = len(turbideces_validas)
    por_revisar = len(muestras) - cantidad_valida
    print(f"Registros finales: {len(muestras)}.")
    print(f"Muestras válidas: {cantidad_valida}.")
    print(f"Muestras por revisar: {por_revisar}.")
    promedio = None
    if cantidad_valida > 0:
        promedio = sum(turbideces_validas) / cantidad_valida
        print(f"Turbidez promedio de las muestras válidas: {promedio:.2f} NTU.")
    else:
        print("Sin muestras válidas; no se calcula el promedio.")
    return cantidad_valida, por_revisar, promedio


def main():
    # 1. Creación desde diccionarios.
    guardar_muestras(MUESTRAS_INICIALES)
    originales = leer_muestras()
    print(f"1. Creación desde diccionarios: {len(originales)} muestras.")

    # 2. Creación desde listas como alternativa, sin duplicar las muestras.
    crear_desde_listas()
    if leer_muestras() != originales:
        raise ValueError("Las dos formas de crear la tabla no coinciden.")
    print("2. Alternativa desde listas: misma tabla comprobada.")

    # 3. Lectura y acceso antes de anexar nuevas capturas.
    for muestra in leer_muestras():
        if muestra["id_muestra"] == "M03":
            print(f"3. Consulta M03: {muestra['turbidez_ntu']} NTU.")

    # 4-6. Agregar, corregir y eliminar, guardando cada paso por separado.
    print(f"4. Muestras agregadas: {agregar_muestras(FILAS_ADICIONALES)}.")
    anterior = actualizar_turbidez("M02", 16.2)
    print(f"5. M02: {anterior} -> 16.2 NTU.")
    print(f"6. M08 eliminada por duplicar M04: {eliminar_muestra('M08')}.")

    # 7-9. Reabrir, convertir, validar y manejar las celdas inválidas.
    # Las capturas a revisar permanecen en el CSV, pero no entran al promedio.
    mostrar_resumen(leer_muestras())


if __name__ == "__main__":
    try:
        main()
    except (OSError, UnicodeError, ValueError, csv.Error) as error:
        raise SystemExit(f"Error al procesar {RUTA.name}: {error}")

# Estado final: M01-M07, M02=16.2 NTU, sin M08; 4 válidas y 3 por revisar.
# Comprobación manual: (45.0 + 16.2 + 5.2 + 2.8) / 4 = 17.30 NTU.
# Es un promedio descriptivo de puntos distintos, no una turbidez de salida
# ni un promedio ponderado por caudal. Repetir el integrador da el mismo estado.
