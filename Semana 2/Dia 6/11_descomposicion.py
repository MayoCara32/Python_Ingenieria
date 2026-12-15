def calcular_subtotal(cantidad, precio_unitario):
    return cantidad * precio_unitario


def agregar_cargo(subtotal, cargo):
    return subtotal + cargo


subtotal = calcular_subtotal(4, 25)
total = agregar_cargo(subtotal, 10)
print("Total:", total)