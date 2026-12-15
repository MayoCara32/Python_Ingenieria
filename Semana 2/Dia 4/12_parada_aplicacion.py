# Problema: simular un llenado y detectar que no progresa por caudal cero.
# Terminar después de un máximo de cinco pasos sin confundirlo con llenado.
volumen_objetivo_l = 12.0
caudal_l_s = 0.0
paso_tiempo_s = 1.0
maximo_pasos = 5
volumen_l = 0.0
pasos = 0

while volumen_l < volumen_objetivo_l and pasos < maximo_pasos:
    volumen_l += caudal_l_s * paso_tiempo_s
    pasos += 1

print(f"Volumen calculado: {volumen_l:.1f} L")
print("Pasos ejecutados:", pasos)

if volumen_l >= volumen_objetivo_l:
    print("Objetivo alcanzado")
else:
    print("Objetivo no alcanzado al agotar los pasos")