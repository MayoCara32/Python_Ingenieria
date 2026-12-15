# Problema: recibir las cuatro capturas iniciales como listas ordenadas.
# Esta es una ALTERNATIVA al programa 02: reconstruye la misma tabla.
# Ejecutarlo reinicia la práctica; todavía no se agregan M05 a M08.
import csv
from pathlib import Path

ruta = Path(__file__).with_name("registro_ingenieria.csv")
campos = ["id_muestra", "etapa", "ph", "turbidez_ntu", "oxigeno_mg_l", "temperatura_c"]
filas = [
    ["M01", "Entrada", 7.2, 45.0, 2.1, 22.5],
    ["M02", "Sedimentador", 7.0, 18.5, 4.8, 23.0],
    ["M03", "Filtro", 7.1, 5.2, 6.1, 22.8],
    ["M04", "Salida", 7.3, 2.8, 7.0, 22.2],
]

# Verificamos el tamaño antes de reemplazar el registro de la planta.
for fila in filas:
    if len(fila) != len(campos):
        raise SystemExit("Una captura no tiene las seis columnas esperadas.")

with ruta.open("w", encoding="utf-8", newline="") as archivo:
    escritor = csv.writer(archivo)
    escritor.writerow(campos)
    escritor.writerows(filas)

print(f"{ruta.name}: {len(filas)} muestras guardadas desde listas.")
print("Estado esperado: exactamente la misma tabla que produce el programa 02.")
# Continúa con 05 y 06: consultar no debe cambiar los datos guardados.
