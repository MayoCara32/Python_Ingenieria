# Problema: una bomba entrega 1 L en 3 s y debe suministrar 100 L.
# Comparar el tiempo calculado con el caudal completo y redondeado a 2 decimales.
# Suponer caudal constante; el redondeo temprano se usa solo para comparar.
volumen_prueba_l = 1.0
tiempo_prueba_s = 3.0
volumen_objetivo_l = 100.0

caudal_l_s = volumen_prueba_l / tiempo_prueba_s
caudal_redondeado_l_s = round(caudal_l_s, 2)
tiempo_s = volumen_objetivo_l / caudal_l_s
tiempo_con_redondeo_s = volumen_objetivo_l / caudal_redondeado_l_s
diferencia_s = tiempo_con_redondeo_s - tiempo_s

print(f"Tiempo con caudal completo: {tiempo_s:.2f} s")
print(f"Tiempo con caudal redondeado: {tiempo_con_redondeo_s:.2f} s")
print(f"Diferencia por redondeo temprano: {diferencia_s:.2f} s")