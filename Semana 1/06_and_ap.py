# Problema: verificar si un caudal está entre 2.8 y 3.2 L/s.
# Ambos límites están incluidos y deben cumplirse simultáneamente.
caudal_l_s = 3.21
limite_inferior_l_s = 2.8
limite_superior_l_s = 3.2

cumple_caudal = (
    caudal_l_s >= limite_inferior_l_s
    and caudal_l_s <= limite_superior_l_s
)

print("Cumple el intervalo:", cumple_caudal)