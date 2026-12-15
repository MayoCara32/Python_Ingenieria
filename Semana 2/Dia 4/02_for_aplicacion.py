# Problema: emitir el reporte de tres ensayos ideales idénticos de caudal.
# Cada ensayo entrega 24.5 L en 8.0 s; no son lecturas de un sensor real.
ensayos = int(input("Ingresa la cantidad de ensayos a realizar: "))

for numero_ensayo in range(1, ensayos+1):
    volumen_l = float(input("ingresa el volumen en litros: "))
    tiempo_s = float(input("ingresa el tiempo en segundos: "))
    caudal_l_s = volumen_l / tiempo_s
    print(f"Ensayo {numero_ensayo}: {caudal_l_s:.4f} L/s")