# Problema: estimar el volumen entregado cada 2 s, de 0 a 10 s.
# El caudal es constante de 3 L/s; se calcula volumen entregado.
caudal_l_s = 3.0

for tiempo_s in range(0, 11, 2):
    volumen_l = caudal_l_s * tiempo_s
    print(f"Tiempo: {tiempo_s} s; volumen: {volumen_l:.1f} L")