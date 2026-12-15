# Problema: clasificar un caudal respecto al intervalo 2.8 a 3.2 L/s.
# Los extremos están incluidos; el caudal se supone válido.
caudal_l_s = 3.67
limite_inferior_l_s = 2.8
limite_superior_l_s = 3.2

if caudal_l_s < limite_inferior_l_s:
    clasificacion = "Caudal bajo"
elif caudal_l_s > limite_superior_l_s:
    clasificacion = "Caudal alto"
else:
    clasificacion = "Aceptable"

print(clasificacion)