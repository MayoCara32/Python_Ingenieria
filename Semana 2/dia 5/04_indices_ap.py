# Problema: corregir una transcripción del segundo ensayo de volumen.
# El registro correcto es 24.5 L y el ensayo duró 8 s.
volumenes_l = [22.4, 24.0, 25.6]
volumenes_l[1] = 24.5
tiempo_s = 8.0
caudal_segundo_l_s = volumenes_l[1] / tiempo_s

print("Volúmenes corregidos en L:", volumenes_l)
print(f"Caudal del segundo ensayo: {caudal_segundo_l_s:.4f} L/s")