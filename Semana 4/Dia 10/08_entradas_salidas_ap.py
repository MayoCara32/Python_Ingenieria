# Problema: convertir una celda del plan de producción en un dato utilizable.
# El contrato del CSV exige números enteros. El mínimo depende de la columna.
def leer_entero(texto, campo, minimo):
    try:
        valor = int(texto)
    except (ValueError, TypeError):
        raise ValueError(f"{campo}: se esperaba un entero, se recibió {texto!r}.") from None
    if valor < minimo:
        raise ValueError(f"{campo}: debe ser al menos {minimo}.")
    return valor


# Cero piezas es válido, pero un ciclo de cero segundos no describe esta estación.
for campo, texto, minimo in [("piezas", "0", 0), ("ciclo_s", "30", 1),
                             ("ciclo_s", "0", 1), ("piezas", "2.5", 0)]:
    try:
        print(campo, "aceptado:", leer_entero(texto, campo, minimo))
    except ValueError as error:
        print("Revisar la captura:", error)
