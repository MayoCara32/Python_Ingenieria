# Problema: de 127 piezas fabricadas, 7 se rechazan.
# Empacar las piezas útiles en cajas de 16 y calcular cuántas sobran.
piezas_fabricadas = 127
piezas_rechazadas = 7
capacidad_caja = 16

piezas_utiles = piezas_fabricadas - piezas_rechazadas
cajas_completas = piezas_utiles // capacidad_caja
piezas_sobrantes = piezas_utiles % capacidad_caja
piezas_reconstruidas = cajas_completas * capacidad_caja + piezas_sobrantes

print("Piezas útiles:", piezas_utiles)
print("Cajas completas:", cajas_completas)
print("Piezas sobrantes:", piezas_sobrantes)
print("Piezas contabilizadas:", piezas_reconstruidas)