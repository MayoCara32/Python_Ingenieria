# Tema: convertir una petición abierta en una pregunta que se pueda comprobar.
# Una ficha con claves fijas permite revisar el alcance antes de programar.
ficha = {
    "pregunta": "¿Cabe el texto en un campo de longitud limitada?",
    "entradas": ["texto", "limite_caracteres"],
    "salidas": ["cantidad_caracteres", "cabe"],
    "criterio": "Se acepta también el texto que ocupa exactamente el límite.",
}
for clave, contenido in ficha.items():
    print(clave, "→", contenido)

# Un ejemplo concreta el significado de «cabe» para quien vaya a implementar.
texto = "luna"
print("Ejemplo:", texto, len(texto), "caracteres, cabe en 4:", len(texto) <= 4)
