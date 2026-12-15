# Problema: estimar caudal y clasificarlo entre 2.8 y 3.2 L/s.
# El ensayo exige volumen y tiempo positivos antes de dividir.
volumen_l = 24.5
tiempo_s = 18.0

if volumen_l > 0 and tiempo_s > 0:
    caudal_l_s = volumen_l / tiempo_s
    print(f"Caudal medio: {caudal_l_s:.4f} L/s")

    if 2.8 <= caudal_l_s <= 3.2:
        print("Aceptable")
    else:
        print("Fuera de especificación")
else:
    print("Datos inválidos: volumen y tiempo deben ser positivos")