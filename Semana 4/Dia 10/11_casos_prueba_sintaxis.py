# Tema: organizar una tabla de pruebas con entradas y resultados de referencia.
def cabe_texto(texto, limite):
    return len(texto) <= limite


# Se decide el esperado antes de ejecutar la función para poder detectar errores.
casos = [("vacío", "", 0, True), ("exacto", "sol", 3, True),
         ("exceso", "sol", 2, False)]
for nombre, texto, limite, esperado in casos:
    obtenido = cabe_texto(texto, limite)
    assert obtenido == esperado, f"{nombre}: se esperaba {esperado}, se obtuvo {obtenido}"
    print(nombre, "correcto")
# Cambia <= por < y observa qué casos permiten descubrir el defecto.
