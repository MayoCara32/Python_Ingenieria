# Tema: distinguir el valor que se calcula de la unidad usada para mostrarlo.
# El sufijo del nombre indica qué significa cada número dentro de una expresión.
minutos = 2
segundos_adicionales = 15
duracion_s = minutos * 60 + segundos_adicionales
duracion_min = duracion_s / 60

print("Duración en segundos:", duracion_s)
print(f"Duración en minutos: {duracion_min:.2f}")
# El formato .2f solo afecta a la impresión. Conserva la magnitud original
# para comparar dos duraciones aunque sus etiquetas redondeadas coincidan.
