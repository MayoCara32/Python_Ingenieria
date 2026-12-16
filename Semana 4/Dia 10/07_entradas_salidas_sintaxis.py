# Tema: definir qué acepta una función y qué resultado entrega a quien la llama.
def espacio_libre(capacidad, ocupados):
    """Devuelve los lugares libres, incluyendo cero si se llenó el cupo."""
    if ocupados < 0 or capacidad < ocupados:
        raise ValueError("La ocupación debe estar entre cero y la capacidad.")
    return capacidad - ocupados


# return permite reutilizar el resultado en una decisión o en una impresión.
libres = espacio_libre(8, 6)
print("Lugares libres:", libres)
print("Admite otra entrada:", libres > 0)
