# Suma de elementos de una lista
valores = [2, 4, 6]

print("Suma:", sum(valores))
print("Suma de lista vacía:", sum([]))
print("*"*40)
# Problema: obtener el volumen total recolectado en tres ensayos.
# Todos los datos representan litros de líquido.
volumenes_l = [22.4, 24.5, 25.6]
volumen_total_l = sum(volumenes_l)

print(f"Volumen total: {volumen_total_l:.2f} L")

#Minimo de valores
valores = [30, 10, 40]
menor = min(valores)

print("Valor mínimo:", menor)
print("*"*40)
# Problema: estimar el tiempo para entregar 120 L
# utilizando el menor caudal observado.
# Los caudales están en L/s y son positivos; se supone caudal constante.
caudales_l_s = [2.8, 3.0625, 3.2]
volumen_objetivo_l = 120.0

if len(caudales_l_s) > 0:
    caudal_minimo_l_s = min(caudales_l_s)
    tiempo_s = volumen_objetivo_l / caudal_minimo_l_s
    print(f"Caudal mínimo: {caudal_minimo_l_s:.4f} L/s")
    print(f"Tiempo estimado: {tiempo_s:.2f} s")
else:
    print("No hay caudales registrados")
    
#Maximo de valores
valores = [3, 1, 4]
mayor = max(valores)

print("Valor máximo:", mayor)
# Problema: revisar si la temperatura máxima registrada supera 75 °C.
# El límite se establece solo para este ejercicio de reporte.
temperaturas_c = [70.0, 74.5, 76.2, 73.8]
limite_c = 75.0

if len(temperaturas_c) > 0:
    temperatura_maxima_c = max(temperaturas_c)
    print(f"Temperatura máxima: {temperatura_maxima_c:.1f} °C")

    if temperatura_maxima_c > limite_c:
        print("Se registró una temperatura superior al límite")
else:
    print("No hay temperaturas registradas")