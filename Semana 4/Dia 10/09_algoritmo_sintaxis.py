# Tema: traducir pasos escritos a instrucciones y seguir una traza.
# Entrada: una secuencia de palabras. Salida: cantidad de caracteres en total.
# 1. Empezar en cero. 2. Acumular la longitud de cada palabra. 3. Dar el total.
def contar_caracteres(palabras):
    total = 0
    for palabra in palabras:
        total += len(palabra)
        print(f"Tras {palabra!r}, total parcial = {total}")
    return total


print("Resultado:", contar_caracteres(["sol", "luna"]))
# Sigue los valores 0, 3 y 7. Una lista vacía devuelve el valor inicial.
