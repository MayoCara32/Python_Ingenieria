# Problema: registrar cuatro mediciones de una planta de tratamiento de agua.
# Las etapas son puntos distintos del proceso; los datos son didácticos.
# Este programa INICIA o REINICIA la práctica: reemplaza el CSV existente.
import csv
from pathlib import Path

# La ruta depende de este script, no de la carpeta desde la que se ejecute.

ruta = Path(__file__).with_name("registro_ingenieria.csv")
campos = ["id_muestra", "etapa", "ph", "turbidez_ntu", "oxigeno_mg_l", "temperatura_c"]

# Unidades: turbidez en NTU, oxígeno en mg/L y temperatura en grados Celsius.
# El pH es adimensional. Cada identificador corresponde a una captura.
muestras = [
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

# Guardamos el encabezado una sola vez y el lote inicial completo.
with ruta.open("w", encoding="utf-8", newline="") as archivo:
    escritor = csv.DictWriter(archivo, fieldnames=campos)
    escritor.writeheader()
    escritor.writerows(muestras)

print(f"{ruta.name}: {len(muestras)} muestras guardadas desde diccionarios.")

print("Estado esperado: M01 a M04; turbidez de M02 = 18.5 NTU.")
# Continúa con 03 y 04 para construir esta misma tabla usando listas.
