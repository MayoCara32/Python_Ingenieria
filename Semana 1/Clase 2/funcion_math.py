import math


numero = 81.0
raiz = math.sqrt(numero)

print("Pi:", math.pi)
print("Raíz cuadrada:", raiz)

# Problema: obtener el área de una sección circular de diámetro 0.5 m.
# Usar A = pi * d**2 / 4 y recuperar d = sqrt(4 * A / pi).
diametro_m = 0.5
area_m2 = math.pi * diametro_m ** 2 / 4
diametro_verificado_m = math.sqrt(4 * area_m2 / math.pi)

print("Área de la sección:", area_m2, "m²")
print("Diámetro recuperado:", diametro_verificado_m, "m")

valor = 3.0625

print(f"Valor sin formato específico: {valor}")
print(f"Valor con dos decimales: {valor:.2f}")
print("Valor numérico conservado:", valor)