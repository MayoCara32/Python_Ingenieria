# Problema: localizar la primera temperatura que supera 80 °C.
# Terminar la búsqueda al encontrarla; el límite es didáctico.
temperaturas_c = [60.0, 68.0, 74.0, 82.0, 70.0]
limite_c = 80.0
primera_excedencia = 0

for indice in range(len(temperaturas_c)):
    if temperaturas_c[indice] > limite_c:
        primera_excedencia = indice + 1
        print(f"Primera excedencia en la medición {primera_excedencia}")
        print(f"Temperatura: {temperaturas_c[indice]:.1f} °C")
        break

if primera_excedencia == 0:
    print("Ninguna temperatura supera el límite")