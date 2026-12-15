# Problema: revisar cuántos ensayos faltan para completar un plan de cinco.
# Se han registrado tres volúmenes y no existen registros duplicados.
volumenes_l = [22.4, 24.5, 25.6]
ensayos_planeados = 5
registrados = len(volumenes_l)
faltantes = ensayos_planeados - registrados

print("Ensayos registrados:", registrados)
print("Ensayos faltantes:", faltantes)