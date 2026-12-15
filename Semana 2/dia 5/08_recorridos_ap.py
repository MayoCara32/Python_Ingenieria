# Problema: calcular el caudal de cada ensayo conservado en una lista.
# Cada volumen está en L y corresponde a un intervalo de 8 s.
volumenes_l = [22.4, 24.5, 25.6]
tiempo_s = 8.0
indice = 0

while indice < len(volumenes_l):
    caudal_l_s = volumenes_l[indice] / tiempo_s
    print(f"Ensayo {indice + 1}: {caudal_l_s:.4f} L/s")
    indice += 1