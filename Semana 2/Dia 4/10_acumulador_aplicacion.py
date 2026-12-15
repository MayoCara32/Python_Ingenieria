# Problema: obtener volumen total y caudal promedio de cinco ensayos.
# Se simulan volúmenes de 22, 24, 26, 28 y 30 L; cada ensayo dura 8 s.
cantidad_ensayos = 5
tiempo_ensayo_s = 8.0
volumen_total_l = 0.0
suma_caudales_l_s = 0.0

for numero_ensayo in range(1, cantidad_ensayos + 1):
    volumen_l = 20.0 + 2.0 * numero_ensayo
    caudal_l_s = volumen_l / tiempo_ensayo_s
    volumen_total_l += volumen_l
    suma_caudales_l_s += caudal_l_s

caudal_promedio_l_s = suma_caudales_l_s / cantidad_ensayos

print(f"Volumen total: {volumen_total_l:.1f} L")
print(f"Caudal promedio: {caudal_promedio_l_s:.2f} L/s")