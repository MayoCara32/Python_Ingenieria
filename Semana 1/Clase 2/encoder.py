# Problema: se registra el texto "2400" como conteo de un encoder.
# En este ejercicio, cada revolución corresponde a 800 pulsos contados.
# Convertir el registro y determinar las revoluciones acumuladas.
pulsos_texto = "2450"
pulsos_por_revolucion = 800

pulsos = int(pulsos_texto)
revoluciones = pulsos / pulsos_por_revolucion

print("Pulsos contados:", pulsos)
print("Revoluciones:", revoluciones)
print("Tipo de dato de pulsos:", type(revoluciones))