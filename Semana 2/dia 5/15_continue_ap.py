# Problema: calcular caudales y omitir volúmenes no positivos.
# Cada ensayo dura 8 s; conservar los resultados válidos en otra lista.
volumenes_l = [22.4, 0.0, -5.0, 24.5, 25.6]
tiempo_s = 8.0
caudales_validos_l_s = []
indice = 0

while indice < len(volumenes_l):
    volumen_l = volumenes_l[indice]
    indice += 1

    if volumen_l <= 0:
        print(f"Medición {indice} descartada")
        continue

    caudal_l_s = volumen_l / tiempo_s
    caudales_validos_l_s.append(caudal_l_s)

print("Caudales válidos en L/s:", caudales_validos_l_s)