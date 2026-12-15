# Problema: reportar el caudal medio de 24.5 L recolectados en 8.0 s.
# Mostrar el caudal con dos decimales y conservar el resultado del cálculo.
numero_ensayo = 7
volumen_l = 24.5
tiempo_s = 8.0
caudal_l_s = volumen_l / tiempo_s

print(f"Ensayo {numero_ensayo}")
print(f"Volumen: {volumen_l:.1f} L")
print(f"Tiempo: {tiempo_s:.1f} s")
print(f"Caudal medio: {caudal_l_s:.2f} L/s")