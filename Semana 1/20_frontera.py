# Problema: clasificar 3.2004 L/s frente a un máximo de 3.2 L/s.
# Comparar el valor completo antes de presentar decimales reducidos.
caudal_l_s = 3.2004

if 2.8 <= caudal_l_s <= 3.2:
    clasificacion = "Aceptable"
else:
    clasificacion = "Fuera del intervalo"

print(f"Caudal con dos decimales: {caudal_l_s:.2f} L/s")
print(f"Caudal para revisión: {caudal_l_s:.4f} L/s")
print(clasificacion)