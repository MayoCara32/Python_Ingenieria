# Problema: detectar si un caudal queda fuera de 2.8 a 3.2 L/s.
# Basta con estar por debajo del mínimo o por encima del máximo.
caudal_l_s = 3
limite_inferior_l_s = 2.8
limite_superior_l_s = 3.2

fuera_de_rango = (
    caudal_l_s < limite_inferior_l_s
    or caudal_l_s > limite_superior_l_s
)

print("Fuera de rango:", fuera_de_rango)