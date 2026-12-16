# Integrador de sintaxis: aplicar una regla, probarla y emitir un informe.
def resumir_texto(texto, limite):
    if limite < 0:
        raise ValueError("El límite debe ser no negativo.")
    cantidad = len(texto)
    return cantidad, cantidad <= limite


def main():
    assert resumir_texto("", 0) == (0, True)
    assert resumir_texto("sol", 2) == (3, False)
    for texto in ["azul", "verde"]:
        cantidad, cabe = resumir_texto(texto, 4)
        print(f"{texto}: {cantidad} caracteres, cabe en el campo: {cabe}")


# Así se puede importar la función para probarla sin imprimir el informe.
if __name__ == "__main__":
    main()
