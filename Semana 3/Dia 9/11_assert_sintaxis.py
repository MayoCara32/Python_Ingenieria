# Tema: comprobar resultados esperados con assert y un mensaje informativo.


def duplicar(numero):
    return numero * 2


resultado = duplicar(4)
assert resultado == 8, "Duplicar 4 debe producir 8."
assert duplicar(0) == 0, "El caso cero debe conservarse."
assert duplicar(-3) == -6, "También deben funcionar los números negativos."
print("Tres comprobaciones correctas.")

# Una condición falsa lanza AssertionError. Aquí se provoca y captura SOLO
# para demostrar el mensaje sin dejar el ejemplo de clase interrumpido.
try:
    assert resultado == 9, "Fallo intencional: 8 no es 9."
except AssertionError as error:
    print("Demostración controlada:", error)

# En pruebas reales, un fallo inesperado no se captura para fingir éxito.
# Ejecuta sin -O: Python puede eliminar assert cuando activa optimizaciones.
# No uses assert para validar entradas externas ni para ejecutar una acción.
# Validar datos requiere if y raise; las comprobaciones revisan el resultado.
