# Tema: convertir el texto leído de un CSV antes de realizar cálculos.
# Este ejemplo contiene solo textos convertibles. Los errores se tratan en 17.
import csv
from io import StringIO

texto = "codigo,cantidad,precio\nA01,3, 12.50 \nA02,2,8.00\n"
with StringIO(texto, newline="") as archivo:
    for registro in csv.DictReader(archivo):
        cantidad_texto = registro["cantidad"]
        precio_texto = registro["precio"].strip()  # Quita espacios exteriores.
        cantidad = int(cantidad_texto)             # Texto entero -> int.
        precio = float(precio_texto)               # Texto decimal -> float.
        subtotal = cantidad * precio
        print(registro["codigo"], type(cantidad).__name__, type(precio).__name__)
        print(f"Subtotal: {subtotal:.2f}")

# + concatena cadenas, pero suma números: no son operaciones equivalentes.
print("Sin convertir:", "3" + "2")
print("Con conversión:", int("3") + int("2"))
print("Número a texto:", str(12.5))

# float acepta punto decimal. "12,5", "ERROR" y "" no son números convertibles.
# int("3.0") falla; int(3.9) trunca y NO es una validación de cantidad entera.
# :.2f cambia la presentación, no redondea ni reemplaza la variable original.
# Convertir con float no garantiza validez: también acepta "nan" e "inf".
# Prueba: cambia el precio a " 10.25 " y comprueba que strip conserva el decimal.
