# Problema: simular la entrega de 12 L a un caudal constante de 3 L/s.
# Usar pasos de 1 s; con estos datos el objetivo coincide con un paso.
volumen_objetivo_l = 12.0
caudal_l_s = 3.0
paso_tiempo_s = 1.0
volumen_l = 0.0
tiempo_s = 0.0

while volumen_l < volumen_objetivo_l:
    volumen_l = volumen_l + caudal_l_s * paso_tiempo_s
    tiempo_s = tiempo_s + paso_tiempo_s
    print(f"Tiempo: {tiempo_s:.1f} s; volumen: {volumen_l:.1f} L")