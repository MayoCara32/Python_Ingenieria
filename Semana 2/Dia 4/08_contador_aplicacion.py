# Problema: contar caudales aceptables en cinco ensayos simulados.
# La fórmula genera 2.6, 2.8, 3.0, 3.2 y 3.4 L/s, no lecturas reales.
# Se acepta el intervalo cerrado de 2.8 a 3.2 L/s.
aceptables = 0
fuera_de_rango = 0

for numero_ensayo in range(1, 6):
    caudal_l_s = (24 + 2 * numero_ensayo) / 10

    if 2.8 <= caudal_l_s <= 3.2:
        aceptables += 1
    else:
        fuera_de_rango += 1

    print(f"Ensayo {numero_ensayo}: {caudal_l_s:.1f} L/s")

print("Ensayos aceptables:", aceptables)
print("Ensayos fuera de rango:", fuera_de_rango)