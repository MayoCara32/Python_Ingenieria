# Tema: validar presencia, estructura y dominio; convertir no basta.
# Usamos datos genéricos ya convertidos para separar validación de conversión.
import math


def validar_valor(valor, minimo, maximo):
    # None representa un dato ausente; 0 puede ser un valor válido.
    # Por eso no usamos "if not valor" para detectar datos faltantes.
    if valor is None:
        return "faltante"
    if not math.isfinite(valor):
        return "no finito"
    if not minimo <= valor <= maximo:
        return "fuera de rango"
    return "válido"


valores = [None, 0.0, 5.0, 10.0, -1.0, 11.0, float("nan"), float("inf")]
for valor in valores:
    print(repr(valor), "->", validar_valor(valor, 0, 10))

# Las fronteras 0 y 10 están incluidas por los operadores <=.
# math.isfinite descarta infinito y NaN antes de comparar límites o promediar.
# La regla depende del problema: un dato numérico puede no ser aceptable.

campos = ["codigo", "valor"]
registros = [
    {"codigo": "A01", "valor": "5"},
    {"codigo": "A02", "valor": ""},        # Celda presente pero vacía.
    {"codigo": "A03", "valor": None},      # Columna que falta en la fila.
    {"codigo": "A04", "valor": "5", None: ["extra"]},
]
for registro in registros:
    completo = True
    if None in registro:
        completo = False
    for campo in campos:
        dato = registro.get(campo)
        # "or" evita llamar strip si el dato es None (cortocircuito).
        if dato is None or dato.strip() == "":
            completo = False
    print(registro["codigo"], "estructura completa:", completo)

# Una estructura completa puede contener "ERROR": aún falta convertir el texto.
# Un identificador repetido exige revisar también los demás registros.
# Prueba: añade "   " como valor; los espacios solos no cuentan como dato.
